import platform

def listen():
    system = platform.system()

    # 🖥️ PC / Laptop (Windows, Linux, macOS)
    if system in ["Windows", "Linux", "Darwin"]:
        try:
            import speech_recognition as sr

            r = sr.Recognizer()
            with sr.Microphone() as source:
                print("Listening...")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source, timeout=5)

            text = r.recognize_google(audio)
            return text

        except Exception as e:
            print("PC Voice Error:", e)
            return ""

    # 📱 Android (APK)
    else:
        try:
            from plyer import speech_recognition
            return speech_recognition.recognize(language="en-US")
        except Exception as e:
            print("Android Voice Error:", e)
            return ""
