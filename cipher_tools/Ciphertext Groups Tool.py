#This code takes in a text, removes all spaces, and then groups the charatcers into regular sections determined by an inputted number and writes it to a file.

text = input("Enter text: ")
group_size = int(input("Enter group size: "))

no_spaces_text = text.replace(" ", "")

split_up_cipher = ""
chunks = [no_spaces_text[i: i + group_size] for i in range(0, len(no_spaces_text),group_size)]
for i in chunks:
    split_up_cipher += i + " "
file = open("Cipher.txt", 'w')
file.write(split_up_cipher)
file.close()