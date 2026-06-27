import sys
import pyaudio
import speech_recognition as sr

print("Python:", sys.executable)
print("PyAudio file:", pyaudio.__file__)
print("SpeechRecognition file:", sr.__file__)

try:
    print("\nMicrophones:")
    for i, name in enumerate(sr.Microphone.list_microphone_names()):
        print(i, name)

    print("\nTrying microphone...")

    with sr.Microphone(device_index=15) as source:
        print("SUCCESS: Mic opened")

except Exception as e:
    print("ERROR:", type(e).__name__)
    print(e)