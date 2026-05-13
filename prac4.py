# Operator Precedence Parsing

stack = []
ip = ""
ter = []

# Input
n = int(input("Enter the number of terminals: "))
ter = list(input("Enter the terminals: "))

# Precedence table
opt = [["" for _ in range(n)] for _ in range(n)]

print("Enter the table values:")

for i in range(n):
    for j in range(n):
        opt[i][j] = input(f"Enter the value for {ter[i]} {ter[j]}: ")

# Display table
print("\n**** OPERATOR PRECEDENCE TABLE ****")

print("\t", end="")
for t in ter:
    print(t, end="\t")
print()

for i in range(n):
    print(ter[i], end="\t")
    for j in range(n):
        print(opt[i][j], end="\t")
    print()

# Stack initialization
stack.append('$')

ip = input("\nEnter the input string: ")

i = 0

print("\nSTACK\t\tINPUT STRING\t\tACTION")

while True:

    # Find top terminal
    top_terminal = None

    for s in reversed(stack):
        if s in ter:
            top_terminal = s
            break

    # Current symbol
    curr = ip[i] if i < len(ip) else None

    # Acceptance condition
    if top_terminal == '$' and curr == '$':
        print("".join(stack), "\t\t", ip[i:], "\t\tAccepted")
        print("\nString is accepted")
        break

    # Find indices
    if top_terminal in ter:
        col = ter.index(top_terminal)
    else:
        print("\nString is not accepted")
        break

    if curr in ter:
        row = ter.index(curr)
    else:
        print("\nString is not accepted")
        break

    relation = opt[col][row]

    # SHIFT
    if relation == '<' or relation == '=':

        action = f"Shift {curr}"

        stack.append(relation)
        stack.append(curr)

        i += 1

    # REDUCE
    elif relation == '>':

        action = "Reduce"

        while stack and stack[-1] != '<':
            stack.pop()

        if stack:
            stack.pop()

    else:
        print("\nString is not accepted")
        break

    # Display steps
    print("".join(stack), "\t\t", ip[i:], "\t\t", action)