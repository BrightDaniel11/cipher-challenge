# Baconian code cipher decoder

BACON_TABLE = {
    "AAAAA": "A", "AAAAB": "B", "AAABA": "C", "AAABB": "D",
    "AABAA": "E", "AABAB": "F", "AABBA": "G", "AABBB": "H",
    "ABAAA": "I", "ABAAB": "J", "ABABA": "K", "ABABB": "L",
    "ABBAA": "M", "ABBAB": "N", "ABBBA": "O", "ABBBB": "P",
    "BAAAA": "Q", "BAAAB": "R", "BAABA": "S", "BAABB": "T",
    "BABAA": "U", "BABAB": "V", "BABBA": "W", "BABBB": "X",
    "BBAAA": "Y", "BBAAB": "Z",
}


def bacon_decode(ciphertext,BACON_TABLE=BACON_TABLE):
    translated_text=""
    ciphertext=ciphertext.replace(" ","")
    five_chunks=[]
    for i in range(len(ciphertext)//5):
        five_chunks.append(ciphertext[i*5:i*5+5])
    for chunk in five_chunks:
        chunk=BACON_TABLE[chunk]
        translated_text+=chunk
    return translated_text

ciphertext=input()
cipher2=ciphertext.replace("1","A").replace("0","B")


print(bacon_decode(cipher2))