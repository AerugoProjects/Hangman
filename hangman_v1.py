import random as rnd
import tkinter as tk

# makes text less blurry
from ctypes import windll
windll.shcore.SetProcessDpiAwareness(1)



######
# Spiellogik
######

# word list to choose from
elements = ["wasserstoff", "helium", "lithium", "beryllium", "bor", "kohlenstoff", "stickstoff", "sauerstoff", "fluor", "neon", "natrium", "magnesium", "aluminium", "silicium", "phosphor", "schwefel", "chlor", "argon"]

# choose one random word from word list 'elements'
unknown_word = rnd.choice(elements)

# counter for false letters
counter_false_letters = 0

# give the number of letters in 'unknown_word'
print(" Das gesuchte Wort hat eine Länge von: " + str(len(unknown_word)))

# create list with items for every letter in 'unkonwn_word'
letters_of_unkown_word = []
for j in range(len(unknown_word)):
    letters_of_unkown_word += ["-"]

# number of maximal errors
max_errors = 5

# gives 5 errors
while counter_false_letters < max_errors:
    # reads input from user
    question_letter = input("Please enter a letter: ")
    # if the letter is part of 'unkown_word', test the position of it
    if question_letter in unknown_word:
        for i in range(len(unknown_word)):
            if question_letter == unknown_word[i]:
                letters_of_unkown_word[i] = question_letter
                if "".join(letters_of_unkown_word) == unknown_word:
                    print("Wort gefunden   = )")
                    exit()
    else:
        print(question_letter + " ist kein Teil vom gesuchten Wort")
        counter_false_letters += 1
        print("Noch " + str(max_errors-counter_false_letters) + " Versuche.")

    print("".join(letters_of_unkown_word))
    print()

# exit at max_errors
if counter_false_letters == max_errors:
    print("Das gesuchte Wort war: " + unknown_word.capitalize())

