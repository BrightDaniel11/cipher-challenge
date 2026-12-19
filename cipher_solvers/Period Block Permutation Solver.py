text = input("Enter text: ").replace(" ", "").upper()

key_input = input("Enter key: ")
key = []

for x in key_input.strip("[]").split(","):
    key.append(int(x))

period = int(input("Enter period: "))

result = ""

for i in range(0, len(text), period):
    block = text[i:i + period]

    for j in range(len(block)):
        if j < len(key):
            result += block[key[j]]

print("Rearranged text:", result)