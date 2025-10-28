from random import randint


with open('C:\\users\owner\desktop\hangman\data\words.txt', 'r', encoding="utf-8") as f:
    words = f.read().splitlines()
    
def choose_secret_word():
    index = randint(0, len(words))
    return words[index]

    
