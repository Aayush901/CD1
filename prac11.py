# Shift Reduce Parser in Python

# Grammar rules
grammar = {
    "E+E": "E",
    "E*E": "E",
    "(E)": "E",
    "id": "E"
}


def shift_reduce_parser(input_string):
    stack = []
    input_buffer = input_string.split() + ['$']

    print(f"{'Stack':<20}{'Input Buffer':<30}{'Action'}")

    while True:
        # Print current state
        print(f"{' '.join(stack):<20}{' '.join(input_buffer):<30}", end="")

        # Try reduction
        reduced = False

        for i in range(len(stack)):
            substring = ''.join(stack[i:])

            if substring in grammar:
                # Reduce
                stack = stack[:i]
                stack.append(grammar[substring])

                print(f"Reduce {substring} -> {grammar[substring]}")
                reduced = True
                break

        if reduced:
            continue

        # Shift operation
        if input_buffer:
            symbol = input_buffer.pop(0)

            if symbol == '$':
                if stack == ['E']:
                    print("Accept")
                    break
                else:
                    print("Error")
                    break

            stack.append(symbol)
            print(f"Shift {symbol}")

        else:
            print("Error")
            break


# Test input
input_string = "id + id * id"

shift_reduce_parser(input_string)