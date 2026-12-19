from math import log
import nltk
from nltk.corpus import gutenberg
# nltk.download('gutenberg')   # run once if you haven't already


def table(corpus):
        tetragram_frequency_table = {}
        for i in range(0, len(corpus) - 3):
            word = corpus[i: i + 4]
            if word in tetragram_frequency_table:
                tetragram_frequency_table[word] += 1
            else:
                tetragram_frequency_table[word] = 1
        return tetragram_frequency_table


# build the english table ONCE, not on every fitness call
english_corpus = gutenberg.raw('austen-emma.txt')
english_corpus = ''.join(char for char in english_corpus.lower() if char.isalpha())
english_tetragram_frequency_table = table(english_corpus)
total = len(english_corpus) - 3
for tetragram in english_tetragram_frequency_table:
    english_tetragram_frequency_table[tetragram] /= total


def tetrafitness(text):
    input_text = text.lower()   # corpus is lowercase, decoded text was uppercase

    # compares values in table to those in input text to find fitness (closer to 0 is closer to english)
    fitness = 0
    for i in range(len(input_text) - 3):
        tetragram = input_text[i: i + 4]
        if tetragram in english_tetragram_frequency_table:
            fitness += log(english_tetragram_frequency_table[tetragram])
        else:
            fitness += log(0.0000000000000000000001)
    fitness = fitness/(len(input_text) - 3)
    return(fitness)


from collections import Counter
import copy
import random

def pair_freq(pairs):
    return dict(Counter(pairs).most_common())

common_letters="ETAOINSRHDLUCMFYWGPBVKXQJZ"

def cipher_pairs(ciphertext):
    pairs=[]
    for i in range(len(ciphertext)//2):
        pairs.append(ciphertext[i*2:i*2+2])
    return pairs

def griddecoder(row,col,alphabet,pairs):
    text=""
    for i in pairs:
        r=row.index(i[0])
        c=col.index(i[1])
        pos=r*len(col)+c
        letter=alphabet[pos]
        text+=letter
    return text

def build_alphabet(rows, cols, pairs, blank=""):
    ranked = [p for p, _ in Counter(pairs).most_common()]
    guess = {(p[0], p[1]): common_letters[i] for i, p in enumerate(ranked)}
    return [guess.get((r, c), blank) for r in rows for c in cols]

def swap_two_letters(alphabet, blank=""):
    new = alphabet[:]
    positions = [i for i, ch in enumerate(new) if ch != blank]
    if len(positions) < 2:
        return new
    a, b = random.sample(positions, 2)
    new[a], new[b] = new[b], new[a]
    return new

rows=["U","V","W","X","Y","Z"]
cols=rows
cipher_text=input()
cipher_text=cipher_text.replace(" ","").upper()   # .upper() so lowercase input still works
pairs=cipher_pairs(cipher_text)
alphabet=build_alphabet(rows,cols,pairs)

def hill_climbing(rows,cols,alphabet,pairs):
    parent=alphabet
    decode1=griddecoder(rows,cols,parent,pairs)
    fitness1=tetrafitness(decode1)      # computed once, carried forward
    num=0

    while num<1000:
        child=swap_two_letters(parent)
        decode2=griddecoder(rows,cols,child,pairs)
        fitness2=tetrafitness(decode2)
        if fitness2>fitness1:
            parent=child[:]
            decode1=decode2
            fitness1=fitness2
            num=0
        else:
            num+=1
    return parent,decode1               # best parent's decode, not the last child's

best_alphabet,plaintext=hill_climbing(rows,cols,alphabet,pairs)
print(plaintext)