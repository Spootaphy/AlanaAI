
import threading
try:
    import pyttsx3
except ImportError:
    pyttsx3 = None

class Speaker:
    def __init__(self, voice_name=None, rate=185):
        self.voice_name = voice_name
        self.rate = rate
        self._engine = None
        if pyttsx3:
            self._engine = pyttsx3.init()
            self._engine.setProperty('rate', rate)
            if voice_name:
                for v in self._engine.getProperty('voices'):
                    if voice_name.lower() in v.name.lower():
                        self._engine.setProperty('voice', v.id)
                        break

    def speak(self, text:str):
        if not self._engine:
            return
        def run():
            self._engine.say(text)
            self._engine.runAndWait()
        t = threading.Thread(target=run, daemon=True)
        t.start()

# NOTE: For realistic neural TTS, integrate Coqui TTS (local) if available.
# This module defaults to pyttsx3 to stay fully local and dependency-light.
