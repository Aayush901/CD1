# -------------------------------------
# String Validation (Predictive Logic)
# -------------------------------------

string = input("Enter The String To Be Checked: ")

state = 0
count = 0

print("\n The string must begin with 'a' and terminate with 'b'")
print("The Grammar Is:")
print("\tS -> aS\n\tS -> Sb\n\tS -> ab")

while count < len(string):
    if state == 0:
        if string[count] == 'a':
            state = 1
        else:
            state = 3

    elif state == 1:
        if string[count] == 'a':
            state = 1
        elif string[count] == 'b':
            state = 2
        else:
            state = 3

    elif state == 2:
        if string[count] == 'b':
            state = 2
        else:
            state = 3

    count += 1

    if state == 3:
        break

# Final Check
if state == 2:
    print("\nString is accepted")
else:
    print("\nString is not accepted")