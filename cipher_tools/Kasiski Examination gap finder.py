min_length = int(input("Minimum repeat length: "))

text = ""
matches = []

for i in range(len(text)):
    for j in range(i + 1, len(text)):
        if text[i] == text[j]:
            if i == 0 or text[i - 1] != text[j - 1]:
                length = 0
                while j + length < len(text):
                    if text[i + length] == text[j + length]:
                        length = length + 1
                    else:
                        break
                if length >= min_length:
                    matches.append([length, i, j])


matches.sort(reverse=True)
print()
print("Found", len(matches), "repeats of length", min_length, "or more")
print()

gaps = []

for match in matches:
    length = match[0]
    i = match[1]
    j = match[2]
    gap = j - i
    gaps.append(gap)
    print("Length:", length)
    print("String:", text[i:i + length])
    print("First at:", i)
    print("Again at:", j)
    print("Gap:", gap)
    print()


print("How many gaps each number divides into:")

for factor in range(2, 61):
    count = 0

    for gap in gaps:
        if gap % factor == 0:
            count = count + 1
    if count == len(gaps) and len(gaps) > 0:
        print(factor, "divides all", len(gaps), "gaps")