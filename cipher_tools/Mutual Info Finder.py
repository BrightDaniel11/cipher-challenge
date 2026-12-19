import math
from collections import Counter
from itertools import permutations

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
file = "cipher1.txt"
block_size = 18


def mi(x, y):
    n = len(x)
    p_x = Counter(x)
    p_y = Counter(y)
    p_xy = Counter(zip(x, y))
    total = 0.0
    
    for (a, b), count in p_xy.items():
        p = count / n
        expected = (p_x[a] / n) * (p_y[b] / n)
        total += p * math.log2(p / expected)

    return total

text = open(file).read()
symbols = []

for c in text:
    if c in alphabet:
        symbols.append(c)

blocks = []
for i in range(0, len(symbols) - block_size + 1, block_size):
    block = ""
    for j in range(i, i + block_size):
        block += symbols[j]
    blocks.append(block)

mi_scores = {}

for p in range(block_size):
    for q in range(block_size):
        if p != q:
            x = []
            y = []
            for block in blocks:
                x.append(block[p])
                y.append(block[q])
            mi_scores[(p, q)] = mi(x, y)

scores = []

for p in range(block_size):
    for q in range(p + 1, block_size):
        scores.append((mi_scores[(p, q)], p, q))

scores.sort(reverse=True)

used = set()
pairs = []

for score, p, q in scores:
    if p not in used and q not in used:
        pairs.append((p, q))
        used.add(p)
        used.add(q)

    if len(pairs) == block_size // 2:
        break

print("Selected pairs:", pairs)

oriented = []
for p, q in pairs:
    count_p = 0
    count_q = 0
    
    for block in blocks:
        count_p += 1
        count_q += 1

    letters_p = []
    letters_q = []

    for block in blocks:
        letters_p.append(block[p])
        letters_q.append(block[q])

    if len(set(letters_p)) >= len(set(letters_q)):
        oriented.append((p, q))
    else:
        oriented.append((q, p))

letters = []
for p, q in oriented:
    group = []

    for block in blocks:
        group.append(block[p] + block[q])

    letters.append(group)

inside = {}
across = {}

for a in range(len(pairs)):
    for b in range(len(pairs)):
        if a != b:
            inside[(a, b)] = mi(letters[a], letters[b])
            x = letters[a][:-1]
            y = letters[b][1:]
            across[(a, b)] = mi(x, y)

best_score = -1
best_order = []

for order in permutations(range(len(pairs))):
    score = across[(order[-1], order[0])]

    for i in range(len(order) - 1):
        score += inside[(order[i], order[i + 1])]

    if score > best_score:
        best_score = score
        best_order = order

key = []

for number in best_order:
    p = oriented[number][0]
    q = oriented[number][1]
    key.append(p)
    key.append(q)


print("\nBest key:", key)
print("Best score:", round(best_score, 5))
print("Period:", block_size)