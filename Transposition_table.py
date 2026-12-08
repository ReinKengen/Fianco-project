class TranspositionTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def store(self, key, attributes):
        index = key % self.size
        self.table[index] = (key, attributes)

    def retrieve(self, key):
        index = key % self.size
        entry = self.table[index]
        if entry and entry[0] == key:
            return entry[1]
        else:
            return None
