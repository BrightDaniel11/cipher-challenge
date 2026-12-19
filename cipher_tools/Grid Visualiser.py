num_columns = int(input("Number of columns: "))
columns = []

for i in range(num_columns):
    columns.append(input(f"Column {i + 1} letter: ").upper())


num_rows = int(input("\nNumber of rows: "))
rows = []

for i in range(num_rows):
    rows.append(input(f"Row {i + 1} letter: ").upper())


num_blanks = (num_columns * num_rows) - 26
blanks = []

for i in range(num_blanks):
    column = input("\nBlank column: ").upper()
    row = input("Blank row: ").upper()
    blanks.append((column, row))

alphabet = input("\nEnter alphabet: ").upper()

table = []

for r in range(num_rows):
    row = []
    for c in range(num_columns):
        row.append("-")
    table.append(row)


index = 0

for r in range(num_rows):
    for c in range(num_columns):
        combination = (columns[c], rows[r])
        if combination not in blanks:
            if index < len(alphabet):
                table[r][c] = alphabet[index]
                index += 1

def print_table():
    print("\n    ", end="")
    for c in columns:
        print(f"{c:4}", end="")
    print()
    for r in range(num_rows):
        print(f"{rows[r]:4}", end="")
        for c in range(num_columns):
            print(f"{table[r][c]:4}", end="")
        print()

print_table()

while True:
    answer = input("\nWould you like to swap letters? (Y/N)").upper()
    if answer == "N":
        break
    elif answer == "Y":
        letter1 = input("First letter: ").upper()
        letter2 = input("Second letter: ").upper()
        for r in range(num_rows):
            for c in range(num_columns):
                if table[r][c] == letter1:
                    table[r][c] = letter2

                elif table[r][c] == letter2:
                    table[r][c] = letter1
        print_table()

print_table()