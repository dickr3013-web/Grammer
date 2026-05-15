# main.py
# Main user interface

from grammar import grammar_rules
from recognizer import generate

def main():
    print("-----------------------------------")
    print(" Grammar Recognizer (Python Beginner)")
    print("-----------------------------------")
    print("Grammar rules loaded:")
    for nt, rules in grammar_rules.items():
        print(f"  {nt} -> {' | '.join(rules)}")
    print("-----------------------------------")
    # Use a list of test words instead of input() so it works in read-only editors
    test_words = ["aaab", "ab", "b", "aba", "a"]
    print("\nTesting words automatically:")
    
    for word in test_words:
        if generate("S", grammar_rules, word):
            print(f"Result: '{word}' is Valid [v]")
        else:
            print(f"Result: '{word}' is Invalid [x]")

if __name__ == "__main__":
    main()
