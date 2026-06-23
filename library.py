import os


class DigitalLibrary:
    def __init__(self):
        self.word_index = {}

    def add_book(self, filename):
        with open(filename, "r") as file:
            text = file.read().lower()

        words = text.split()

        for word in words:
            word = word.strip(".,!?;:\"'()[]{}")

            if word not in self.word_index:
                self.word_index[word] = set()

            self.word_index[word].add(os.path.basename(filename))

    def search_word(self, word):
        word = word.lower()

        if word in self.word_index:
            return self.word_index[word]

        return set()

    def display_index(self):
        for word, books in self.word_index.items():
            print(word, "->", books)