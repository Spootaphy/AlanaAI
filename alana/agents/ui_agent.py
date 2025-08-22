
class UIAgent:
    def __init__(self):
        self.busy = False
        self.learning = False
        self.sources = []

    def set_busy(self, busy:bool):
        self.busy = busy

    def set_learning(self, learning:bool):
        self.learning = learning

    def set_sources(self, sources:list):
        self.sources = sources
