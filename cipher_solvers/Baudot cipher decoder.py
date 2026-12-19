#Baudot Cipher Text Decoder

BAUDOT = {
    "00000": ("<NUL>", "<NUL>"),
    "00001": ("E", "3"),
    "00010": ("\n", "\n"),
    "00011": ("A", "-"),
    "00100": (" ", " "),
    "00101": ("S", "'"),
    "00110": ("I", "8"),
    "00111": ("U", "7"),
    "01000": ("\r", "\r"),
    "01001": ("D", "<ENQ>"),
    "01010": ("R", "4"),
    "01011": ("J", "<BEL>"),
    "01100": ("N", ","),
    "01101": ("F", "%"),
    "01110": ("C", ":"),
    "01111": ("K", "("),
    "10000": ("T", "5"),
    "10001": ("Z", "+"),
    "10010": ("L", ")"),
    "10011": ("W", "2"),
    "10100": ("H", "£"),
    "10101": ("Y", "6"),
    "10110": ("P", "0"),
    "10111": ("Q", "1"),
    "11000": ("O", "9"),
    "11001": ("B", "?"),
    "11010": ("G", "&"),
    "11011": ("<FIGS>", "<FIGS>"),
    "11100": ("M", "."),
    "11101": ("X", "/"),
    "11110": ("V", "="),
    "11111": ("<LTRS>", "<LTRS>"),
}



def baudot_decoder(ciphertext):
    letters=True
    translated_text=""
    ciphertext=ciphertext.replace(" ","")
    five_chunks=[]
    for i in range(len(ciphertext)//5):
        five_chunks.append(ciphertext[i*5:i*5+5])
    for chunk in five_chunks:
        if chunk=="11111":
            letters=True
        elif chunk=="11011":
            letters=False
        else:
            if letters:
                chunk=(BAUDOT[chunk])[0]
            else:
                chunk=(BAUDOT[chunk])[1]
        translated_text+=chunk
    return translated_text

print(baudot_decoder(input()))