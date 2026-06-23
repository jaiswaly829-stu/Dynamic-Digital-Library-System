from library import DigitalLibrary

library = DigitalLibrary()

library.add_book("datasets/python_book.txt")
library.add_book("datasets/data_structures.txt")
library.add_book("datasets/ai_book.txt")

word = input("Enter word to search: ")

result = library.search_word(word)

if result:
    print("\nFound In:")
    for book in result:
        print("-", book)
else:
    print("\nWord not found.")