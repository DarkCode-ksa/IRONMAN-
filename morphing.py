class MorphingSystem:
    def __init__(self):
        self.mode = 'A'
    def set_mode(self, mode):
        self.mode = mode
    def apply(self, state):
        if self.mode == 'A': state['velocity'] *= 1.01
        elif self.mode == 'B': state['velocity'] *= 1.02
        return state
