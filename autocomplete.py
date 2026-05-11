''' Autocomplete AI to predict next word
    - It stores each word as a node in a graph
    - Each node is connected to its immediate next word
    - Edge between nodes is assigned a weight based on how frequently they appear in the order
    
    - Train this model over 5-10 text files
    - Give it a small text file which has some missing words and ask the AI to fill these gaps based on what it knows about the relationship between words and their scores
 '''

import sys
from cprint import *

class Word:
    def __init__(self, word):
        self.word = word
    
    def printWord(self):
        print(self.word)

# Adjacency list
# Stores as [word]: [(nextWord1, score), (nextWord2, score)]
wordMap = {}

def displayGraph():
    for token in wordMap.keys():
        print(token.word, end="-> ")
        print([(token[0].word, token[1]) for token in wordMap[token]])
        print()

def cleanWord(word):
    word = word.strip().lower()

    if word[-1] in [".", ",", "?", ":", "$", "₹"]:
        word = word[:-1]
    if len(word) == 0:
        return (False, word)
    if word[0] in [".", ",", "?", ":", "$", "₹"]:
        word = word[1:]
    if len(word) == 0:
        return (False, word)

    return (True, word)

def updateScore(index, token, sentence):

    found = False
    for idx in range(len(wordMap[token])):
        thing = wordMap[token][idx]
        cleanedWord = cleanWord(sentence[index+1])
        if cleanedWord[0] == True:
            word = cleanedWord[1]
        else:
            continue
        if thing[0].word == word:
            found = True
            updatedTuple = (thing[0], thing[1]+1)
            wordMap[token].pop(idx)
            wordMap[token].append(updatedTuple)
            break
    
    if found == False:
        cleanedWord = cleanWord(sentence[index+1])
        if cleanedWord[0] == True:
            word = cleanedWord[1]
        else:
            return
        newWord = Word(word)
        wordMap[token].append((newWord, 1))

# takes a file's content, converts each word into a node (removing punctuation), and adds a weighted edge
def readData(text):
    
    for sentence in text.split("\n"):
        sentence = sentence.split()
        for index in range(len(sentence)):
            word = sentence[index]
            
            cleanedWord = cleanWord(word)
            if cleanedWord[0] == True:
                word = cleanedWord[1]
            else:
                continue
            
            token = None
            for storedToken in wordMap.keys():
                if storedToken.word == word:
                    token = storedToken
                    break
            
            if token == None:
                token = Word(word)
            if token not in wordMap.keys():
                wordMap[token] = []
            if index != len(sentence)-1:
                updateScore(index, token, sentence)

# Read each file one-by-one, add each word as Node and form edges
def trainModel():
    for fileName in ["data.txt"]:
        try:
            f = open(fileName, "r")

            print("Name", f.name)
            cprint.info("Mode: Read") if f.mode == "r" else cprint.warn(f"Mode: {f.mode}")
            
            text = f.read().strip()
            readData(text)

            f.close()
            cprint.info("Closed") if f.closed == True else cprint.fatal("Open", interrupt=False)
            print()
        except Exception as e:
            cprint.fatal("\n --- Error Occurred... Aborting ---", e, sep="\n")
            sys.exit()

if len(sys.argv) == 1 or len(sys.argv[1].strip()) == 0:
    print("Enter a non-empty sentence with a '_' to run the program", "Program exited", sep="\n")
    sys.exit()

print("--- Program Started ---", end="\n\n")

trainModel()
# displayGraph()

def findNextWord(sentence):
    sentence = sentence.split()
    firstWord = None
    secondWord = sentence[0]
    for index in range(1, len(sentence)):
        if secondWord == "_":
            break
        firstWord = secondWord
        secondWord = sentence[index]
    
    token = None
    for storedToken in wordMap.keys():
        if storedToken.word == firstWord:
            token = storedToken
    
    word = None
    maxx = 0
    for thing in wordMap[token]:
        if thing[1] > maxx:
            maxx = thing[1]
            word = thing[0].word

    print("Full Sentence is")
    full_sentence = ""
    for tmp in sentence:
        if tmp == "_":
            full_sentence += word
        else:
            full_sentence += tmp
        full_sentence += " "
    print(full_sentence)


findNextWord(sys.argv[1].strip())
