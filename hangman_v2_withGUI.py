import random as rnd
import tkinter as tk
from tkinter import ttk

# makes gui less blurry
from ctypes import windll
windll.shcore.SetProcessDpiAwareness(1)










##########
#
# DEFINE VARIABLES AND THE UNKNOWN WORD
#
##########

# wordlist
elements = [
    "WASSERSTOFF", "HELIUM", 
    "LITHIUM", "BERYLLIUM", "BOR", "KOHLENSTOFF", "STICKSTOFF", "SAUERSTOFF", "FLUOR", "NEON", 
    "NATRIUM", "MAGNESIUM", "ALUMINIUM", "SILICIUM", "PHOSPHOR", "SCHWEFEL", "CHLOR", "ARGON",
    "KALIUM", "CALCIUM", "GALLIUM", "GERMANIUM", "ARSEN", "SELEN", "BROM", "KRYPTON",
    "RUBIDIUM", "STRONTIUM", "INDIUM", "ZINN", "ANTIMON", "TELLUR", "IOD", "XENON",
    "CAESIUM", "BARIUM", "THALLIUM", "BLEI", "BISMUS", "POLONIUM", "ASTAT", "RADON"
    ]

# chosse random word from wordlist
unknown_word = rnd.choice(elements)

# counter for false letters
counter_false_letters = 0

# maximal number of false letters
max_errors = 10

# first question_letter (needed for the function button_clicked at ButtonAlph
question_letter = 'a'

listQL = []
for j in range(len(unknown_word)):
    listQL += ['-']










##########
#
# FUNCTIONS
#
##########

# function to draw the hanging man
def drawHangman(counter_false_letters):
    if counter_false_letters == 1:
        canv.create_polygon((10, 490), (30, 425), (120, 425), (140, 490))  # line 1
    elif counter_false_letters == 2:
        canv.create_line(75, 73, 75, 425, width=4, fill='black')  # line 2
    elif counter_false_letters == 3:
        canv.create_line(75, 75, 250, 75, width=4, fill='black')  # line 3
    elif counter_false_letters == 4:
        canv.create_line(150, 75, 75, 150, width=4, fill='black')  # line 4
    elif counter_false_letters == 5:
        canv.create_line(250, 73, 250, 150, width=4, fill='black')  # line 5
    elif counter_false_letters == 6:
        canv.create_oval(225, 150, 275, 200, width=4, fill='black')  # line 6 = head
    elif counter_false_letters == 7:
        canv.create_line(250, 200, 250, 275, width=4, fill='black')  # line 7 = body
    elif counter_false_letters == 8:
        canv.create_line(250, 275, 220, 325, width=4, fill='black')  # line 8 = left leg
    elif counter_false_letters == 9:
        canv.create_line(250, 275, 280, 325, width=4, fill='black')  # line 9 = right leg
    elif counter_false_letters == 10:
        canv.create_line(200, 230, 300, 230, width=4, fill='black')  # line 10 = arms

        # create window with message
        temp = tk.Tk()
        label = tk.Label(temp, text="Sie haben verloren.")
        label.pack()
        temp.mainloop()










##########
#
# CLASSES
#
##########

# class for the button
class ButtonAlph:
    def __init__(self, window,col,row,label):
        self.window = window # witch window?
        self.row = row # row in the grid (position)
        self.col = col # column in the grid (position)
        self.label = label

        # create button
        self.button = tk.Button(window, text=label, command=self.changeCol)
        # self.button = tk.Button(window, text=label, command=lambda row = row, column = col: self.changeCol(row,col))
        self.button.grid(row=row, column=col, padx=5, pady=5, ipadx=7, ipady=5)


    def changeCol(self):
        self.button.config(bg='red')
        self.button.config(fg='white')
        self.button_clicked()

    def button_clicked(self):
        # print(self.row, self.col)
        global counter_false_letters
        global listQL
        question_letter = listAlph[self.row-1][self.col]
        if question_letter in unknown_word:
            for i in range(len(unknown_word)):
                if question_letter == unknown_word[i]:
                    letAlph = tk.Label(self.window, text=unknown_word[i])
                    letAlph.grid(row=0, column=i, padx=10, pady=10)
                    listQL[i] = question_letter
                if "".join(listQL) == unknown_word:
                    win = tk.Tk()
                    winLab = tk.Label(win, text='You won!')
                    winLab.pack()
                    win.mainloop()
        else:
            counter_false_letters += 1
            drawHangman(counter_false_letters)

        if counter_false_letters == max_errors:
            lost = tk.Tk()
            lostLab = tk.Label(lost, text="You lost!")
            lostLab.pack()
            lost.mainloop()









##########
#
# BUILDING GUI
#
##########

# create  main application window
root = tk.Tk()


# title of the window
root.title('Hangman')


# columns at the grid
for i in range(15):
    root.columnconfigure(i, weight=1)
root.columnconfigure(15, weight=5)

# rows at the grid
root.rowconfigure(0, weight=5)
root.rowconfigure(1, weight=1)
root.rowconfigure(2, weight=1)


# print alphabeth
listAlph = [
    ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M'],
    ['N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'],
]

#create buttons for the alphabeth
listButAlph = [
    ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm'],
    ['n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'],
]

# create buttons
for row in range(len(listButAlph)):
    for column in range(len(listButAlph[row])):
        butAlph = ButtonAlph(root,column,row+1,listAlph[row][column])
        listButAlph[row][column] = butAlph

# print rectangles for each letter of unknown word
for j in range(len(unknown_word)):
    letUW = tk.Label(root, text='',borderwidth=2,relief=tk.RIDGE)
    letUW.grid(row=0, column=j, ipadx=15, ipady=10)

# create Canvas
canv = tk.Canvas(root, width=400, height=500,borderwidth=2,relief=tk.RIDGE,background='white')
canv.grid(row=0,rowspan=3, column=14, ipadx=10, ipady=10)



# show the window
root.mainloop()