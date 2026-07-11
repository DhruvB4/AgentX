import speech_recognition as sr
import pyttsx3
import ollama
import os
import pyautogui
import time
import asyncio
from datetime import datetime
from PIL import Image

# Windows Native OCR Imports
import winrt.windows.graphics.imaging as imaging
import winrt.windows.media.ocr as ocr
import winrt.windows.storage.streams as streams

# -------------------------
# SPEAK UTILITY
# -------------------------
def speak(text):
    """Speaks the given text using pyttsx3."""
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 170)
        engine.say(str(text))
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print("Speech Error:", e)

# -------------------------
# LISTEN UTILITY
# -------------------------
def listen(recognizer, microphone):
    """Listens to microphone input and converts it to text using a shared microphone."""
    with microphone as source:
        print("\nListening...")
        audio = recognizer.listen(source, phrase_time_limit=8)
    return recognizer.recognize_google(audio).lower()

# -------------------------
# LIGHTNING-FAST NATIVE OCR
# -------------------------
def get_screen_text() -> str:
    """Takes a screenshot and extracts all visible text using native Windows OCR (sub-second speed)."""
    try:
        # 1. Capture screen
        screenshot = pyautogui.screenshot()
        image = screenshot.convert("RGBA")
        
        # 2. Convert to WinRT SoftwareBitmap and run Windows native OCR
        async def run_win_ocr():
            data_writer = streams.DataWriter()
            data_writer.write_bytes(image.tobytes())
            
            bitmap = imaging.SoftwareBitmap(
                imaging.BitmapPixelFormat.RGBA8, 
                image.width, 
                image.height
            )
            bitmap.copy_from_buffer(data_writer.detach_buffer())
            
            engine = ocr.OcrEngine.try_create_from_user_profile_languages()
            if not engine:
                return "Error: Windows OCR engine could not be initialized."
                
            result = await engine.recognize_async(bitmap)
            return result.text
            
        return asyncio.run(run_win_ocr())
    except Exception as e:
        return f"[Failed to read screen text: {e}]"

# -------------------------
# MAIN SCREEN ASSISTANT LOOP
# -------------------------
def main():
    system_prompt = (
        "You are Agent X, a desktop assistant that can see what is on the user's screen.\n"
        "On every turn, the text currently visible on their screen is extracted using high-speed OCR and passed to you as context.\n"
        "Use this screen text context to answer the user's question, debug their code, or explain what is open.\n"
        "Keep answers short and conversational (maximum 2 sentences).\n"
        "Speak naturally as if you are looking at the screen with them."
    )
    
    # We maintain a rolling conversation history (without bloated screen texts)
    messages = [
        {'role': 'system', 'content': system_prompt}
    ]
    
    print("\n=============================================")
    print("      Agent X: Screen Vision Assistant       ")
    print("=============================================")
    speak("Agent X Screen Vision Assistant is online")
    
    # Initialize microphone and recognizer once at startup to save time
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    
    # Configure speech recognition for sensitivity
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True
    recognizer.dynamic_energy_adjustment_damping = 0.15
    recognizer.dynamic_energy_ratio = 1.5
    
    try:
        with microphone as source:
            pass
    except Exception as e:
        print(f"Failed to initialize microphone: {e}")
        speak("I had trouble starting your microphone.")
        
    while True:
        # 1. Listen for user input
        try:
            command = listen(recognizer, microphone)
            print("\nYou:", command)
        except sr.UnknownValueError:
            # Silent or could not recognize
            print("\n[Ambient Silence] Speak a command, or type below:")
            command = input("You (type): ").strip()
            if not command:
                continue
        except Exception as e:
            print(f"\nMicrophone/Listen error: {e}")
            command = input("You (type): ").strip()
            if not command:
                continue
                
        # Exit condition
        if any(term in command.lower() for term in ["exit", "shut up", "goodbye", "quit"]):
            speak("Goodbye Dhruv")
            print("Agent X shutting down.")
            break
            
        # 2. Extract screen text using sub-second native Windows OCR
        print("Reading screen text...")
        ocr_start = time.time()
        screen_text = get_screen_text()
        ocr_duration = time.time() - ocr_start
        print(f"Screen text read in {ocr_duration:.2f} seconds.")
        
        # 3. Create context-aware prompt (temporary for this turn)
        context_prompt = (
            f"[Current Screen Content]\n"
            f"{screen_text}\n"
            f"========================\n"
            f"User Question: {command}"
        )
        
        # We append the context prompt to the temporary query history
        temp_messages = list(messages)
        temp_messages.append({'role': 'user', 'content': context_prompt})
        
        # 4. Query the fast local llama3.2:latest model
        try:
            print("Thinking...")
            start_time = time.time()
            response = ollama.chat(
                model='llama3.2:latest',
                messages=temp_messages
            )
            elapsed_time = time.time() - start_time
            print(f"Response received in {elapsed_time:.2f} seconds.")
            
            # Extract and display the answer
            answer = response.message.content
            print(f"\nAgent X: {answer}")
            speak(answer)
            
            # Append the clean conversation turn (without OCR text) to permanent history
            messages.append({'role': 'user', 'content': command})
            messages.append({'role': 'assistant', 'content': answer})
            
        except Exception as e:
            print(f"Ollama text model error: {e}")
            speak("I couldn't generate a response.")
            
        # Keep history length in check (keep system prompt + last 6 messages)
        if len(messages) > 7:
            messages = [messages[0]] + messages[-6:]

if __name__ == "__main__":
    main()