class WordFrequencyTable:
    def __init__(self, size=10):
        self.size = size
        self.count = 0
        self.table = [[] for _ in range(size)]

    def hash_function(self, word):
        hash_value = 0

        for char in word:
            hash_value = (hash_value * 31 + ord(char))

        return hash_value % self.size

    def load_factor(self):
        return self.count / self.size

    def rehash(self):
        old_table = self.table

        self.size *= 2
        self.table = [[] for _ in range(self.size)]

        for bucket in old_table:
            for item in bucket:
                index = self.hash_function(item["word"])
                self.table[index].append(item)

    def insert(self, word):

        if self.load_factor() > 0.7:
            print(f"\nRehashing... New Size = {self.size * 2}")
            self.rehash()

        index = self.hash_function(word)

        for item in self.table[index]:
            if item["word"] == word:
                item["count"] += 1
                return

        self.table[index].append({
            "word": word,
            "count": 1
        })

        self.count += 1

    def search(self, word):
        index = self.hash_function(word)

        for item in self.table[index]:
            if item["word"] == word:
                return item["count"]

        return 0

    def display(self):
        for bucket in self.table:
            for item in bucket:
                print(f"{item['word']} : {item['count']}")

    def get_top_words(self, n=5):
        words = []

        for bucket in self.table:
            for item in bucket:
                words.append(item)

        words.sort(key=lambda x: x["count"], reverse=True)

        return words[:n]