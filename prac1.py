def identify_comments(file):
    with open(file, "r") as f:
        for i, line in enumerate(f, 1):
            s = line.strip()

            if s.startswith("//"):
                print(f"Line {i}: Single-line comment")

            elif s.startswith("/*") or s.endswith("*/"):
                print(f"Line {i}: Multi-line comment")

            else:
                print(f"Line {i}: Not a comment")


filename = input("Enter file name: ")
identify_comments(filename)