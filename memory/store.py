
class MemoryStore:
    def __init__(self):
        self.data = []

    def add(self, item):
        self.data.append(item)

    def query(self, keyword):
        return [d for d in self.data if keyword in str(d)]
