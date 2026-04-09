import pyttsx3
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 0.9)
engine.say("Hello, this is a voice test for AIVORA")
engine.runAndWait()
print("Voice test completed")
