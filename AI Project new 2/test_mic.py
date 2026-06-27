import pyaudio
import speech_recognition as sr

print("PyAudio Imported Successfully")
print("SpeechRecognition:", sr.__version__)

print("\nMicrophones:")

for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(i, name)