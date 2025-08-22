
# Placeholder hotword detector.
# For production, integrate Porcupine (Picovoice) or Vosk.
import threading, time

class HotwordDetector:
    def __init__(self, phrase='hey alana', enabled=False, callback=None):
        self.phrase = phrase
        self.enabled = enabled
        self.callback = callback
        self._running = False

    def start(self):
        if not self.enabled or self._running:
            return
        self._running = True
        threading.Thread(target=self._loop, daemon=True).start()

    def stop(self):
        self._running = False

    def _loop(self):
        # This is just a stub that simulates a detection every ~60s for demo
        while self._running:
            time.sleep(60)
            if self.callback:
                self.callback(self.phrase)
