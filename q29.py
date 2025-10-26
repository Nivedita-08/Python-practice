#find the denomination of value entered by the user

# Program to find the denomination of a given amount

amount = int(input("Enter the total amount: "))

notes = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]  # available denominations
note_counter = {}

for note in notes:
    if amount >= note:
        count = amount // note       # number of notes of this denomination
        note_counter[note] = count
        amount = amount % note       # remaining amount after using these notes

# Display the result
print("\nDenominations:")
for note, count in note_counter.items():
    print(f"₹{note} × {count}")
