import platform

def speak(text):
    system = platform.system()
    
    if system in ["Windows", "Linux", "Darwin"]:
        try:
            import pyttsx3
            engine = pyttsx3.init()
            engine.setProperty("rate", 165)
            engine.setProperty("volume", 1.0)
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print("TTS Error:", e)
    else:
        try:
            from plyer import tts
            tts.speak(text)
        except Exception as e:
            print("Android TTS Error:", e)
