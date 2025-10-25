class flashcard:
    def __init__(self,word,meaning):
        self.word = word
        self.meaning = meaning

    def __str__(self):
        return self.word+ '('+self.meaning+')'

flash = []
print("WELCOME TO FLASHCARD APPLICATION")

while (True):
    word = input("Enter the word you want to add to flashcard:")
    meaning = input("Enter the meaning of the word:")
    flash.append(flashcard(word,meaning))
    option = input("Do you want to add more flashcards? (yes/no):")
    if (option.lower() != 'yes'):
        break
print("\nYOUR FLASHCARDS:")
for card in flash:
    print(card)