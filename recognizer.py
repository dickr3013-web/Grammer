# recognizer.py
# Core logic for checking if a word belongs to the grammar

def generate(current, grammar, target):
    # If too long → stop
    if len(current) > len(target):
        return False

    # If no non-terminals left
    if current == target:
        return True

    for i in range(len(current)):
        if current[i].isupper():  # Non-terminal
            
            for rule in grammar[current[i]]:
                new_string = current[:i] + rule + current[i+1:]
                
                # Recursively try to generate the target word
                if generate(new_string, grammar, target):
                    return True

            return False

    return False
