from math import log
import nltk
nltk.download("gutenberg")
from nltk.corpus import gutenberg

english_corpus = gutenberg.raw('austen-emma.txt')
english_corpus = ''.join(char for char in english_corpus.lower() if char.isalpha())

# input text here to find freq
input_text = ""

# finds tetragram freq of any text
def table(corpus):
    tetragram_frequency_table = {}
    for i in range(0, len(corpus) - 3):
        word = corpus[i: i + 4]
        if word in tetragram_frequency_table:
            tetragram_frequency_table[word] += 1
        else:
            tetragram_frequency_table[word] = 1
    return tetragram_frequency_table

english_tetragram_frequency_table = table(english_corpus)
total = len(english_corpus) - 3

#finds relative freq
for tetragram in english_tetragram_frequency_table:
    english_tetragram_frequency_table[tetragram] /= total


# compares values in table to those in input text to find fitness (closer to 0 is closer to english)
fitness = 0
for i in range(len(input_text) - 3):
    tetragram = input_text[i: i + 4]
    if tetragram in english_tetragram_frequency_table:
        fitness += log(english_tetragram_frequency_table[tetragram])
    else:
        fitness += log(0.0000000000000000000001)
fitness = fitness/(len(input_text) - 3)
print(fitness)