# DFA Simulation Short Code

states = int(input("Enter number of states: "))

dfa = {}
final = []

# Input transitions
for i in range(states):
    print("\nState", i)

    z = int(input("Next state for 0: "))
    o = int(input("Next state for 1: "))

    dfa[i] = {'0': z, '1': o}

    f = int(input("Final state (0/1): "))

    if f == 1:
        final.append(i)

# Initial state
start = int(input("\nEnter initial state: "))

# Input string
s = input("Enter binary string: ")

state = start

print("\nVisited Path:", end=" ")

for ch in s:
    print(state, end=" -> ")
    state = dfa[state][ch]

print(state)

# Result
if state in final:
    print("Accepted")
else:
    print("Rejected")