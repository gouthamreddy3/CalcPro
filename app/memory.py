class MemoryManager:

    def __init__(self):
        self.value = 0.0

    def clear(self):
        self.value = 0.0

    def recall(self):
        return self.value

    def add(self, number):
        self.value += float(number)
        return self.value

    def subtract(self, number):
        self.value -= float(number)
        return self.value

    def is_empty(self):
        return self.value == 0.0
