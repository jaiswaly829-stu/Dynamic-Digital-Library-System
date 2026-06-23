class ChainingHashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        hash_value = 0

        for char in key:
            hash_value = (hash_value * 31 + ord(char))

        return hash_value % self.size

    def insert(self, key):
        index = self.hash_function(key)

        if key not in self.table[index]:
            self.table[index].append(key)

    def search(self, key):
        index = self.hash_function(key)

        return key in self.table[index]

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"{i}: {bucket}")