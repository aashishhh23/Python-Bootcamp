import sounddevice as sd
import numpy as np
import speech_recognition as sr
import pyttsx3
import serial   # Arduino/PLC communication
import datetime

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def record_audio(duration=5, fs=16000):
    print("Listening...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.int16)
    sd.wait()
    return audio

def recognize_speech():
    r = sr.Recognizer()
    audio_data = record_audio()
    audio_bytes = audio_data.tobytes()
    audio = sr.AudioData(audio_bytes, 16000, 2)
    try:
        text = r.recognize_google(audio, language="en-IN")
        print("You said:", text)
        return text.lower()
    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return ""
    except sr.RequestError:
        speak("Speech Recognition service error.")
        return ""

# Setup Arduino/PLC serial connection (update COM port)
try:
    ser = serial.Serial('COM3', 9600, timeout=1)  # change COM3 to your Arduino/PLC port
    speak("Hardware connected successfully.")
except:
    ser = None
    speak("Warning: Hardware not connected.")

def send_to_hardware(command):
    if ser:
        ser.write(command.encode())
        speak(f"Command sent to hardware: {command}")
    else:
        speak("No hardware connection available.")

# Main Jarvis loop
if __name__ == "__main__":
    speak("Hello Aashish, Jarvis is ready for SIH demo.")
    while True:
        command = recognize_speech()
        if command:
            if "start test" in command:
                speak("Starting MCB short circuit test safely.")
                send_to_hardware("START")

            elif "stop test" in command:
                speak("Stopping MCB test. System is safe now.")
                send_to_hardware("STOP")

            elif "status" in command:
                speak("Fetching test status from hardware.")
                send_to_hardware("STATUS")

            elif "tell time" in command:
                now = datetime.datetime.now().strftime("%H:%M:%S")
                speak("The time is " + now)

            elif "stop" in command or "exit" in command or "quit" in command:
                speak("Goodbye Aashish! Ending Jarvis session.")
                break

            else:
                speak("You said " + command)
