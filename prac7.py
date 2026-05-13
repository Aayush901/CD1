import re

def check_string(s):
    
    # Pattern definitions
    pattern_a_star = r'^a*$'
    pattern_a_star_b_plus = r'^a*b+$'
    pattern_abb = r'^abb$'

    if re.fullmatch(pattern_a_star, s):
        print("String belongs to language: a*")

    elif re.fullmatch(pattern_a_star_b_plus, s):
        print("String belongs to language: a*b+")

    elif re.fullmatch(pattern_abb, s):
        print("String belongs to language: abb")

    else:
        print("String does NOT belong to any given language")


# User Input
string = input("Enter a string: ")
check_string(string)