# ============ SCANNER IMPLEMENTATION ============

import string

# Your existing automaton configuration
letters = string.ascii_letters
exclude = "pvcdtresaojfm"
filtered_letters = "".join([ch for ch in letters if ch not in exclude])
digits = "0123456789"

start_state = "q0"
final_states = {
    "q13": "KEYWORD", "q16": "KEYWORD", "q11": "IDENTIFIER",
    "q9": "KEYWORD", "q100": "KEYWORD", "q25": "KEYWORD", "q20": "KEYWORD",
    "q61": "KEYWORD", "q36": "KEYWORD", "q114": "SPECIAL-CHAR",
    "q27": "CONSTANT", "q29": "CONSTANT", "q81": "KEYWORD",
    "q41": "KEYWORD", "q37": "KEYWORD", "q102": "KEYWORD", "q59": "KEYWORD",
    "q57": "KEYWORD", "q118": "KEYWORD", "q71": "KEYWORD", "q74": "KEYWORD",
    "q91": "KEYWORD", "q84": "KEYWORD", "q52": "KEYWORD", "q50": "KEYWORD",
    "q31": "KEYWORD", "q104": "SPECIAL-CHAR", "q105": "SPECIAL-CHAR",
    "q106": "SPECIAL-CHAR", "q107": "SPECIAL-CHAR", "q108": "SPECIAL-CHAR",
    "q109": "SPECIAL-CHAR", "q113": "SPECIAL-CHAR", "q110": "SPECIAL-CHAR",
    "q111": "SPECIAL-CHAR", "q112": "SPECIAL-CHAR", "q26": "CONSTANT",
    "q92": "SPECIAL-CHAR", "q103": "SPECIAL-CHAR", "q116": "SPECIAL-CHAR",
    "q115": "SPECIAL-CHAR", "q117": "SPECIAL-CHAR",
}

KW_transition = {
    ("q0", "p"): "q1", ("q1", "r"): "q2", ("q2", "o"): "q3", ("q3", "g"): "q4",
    ("q4", "r"): "q5", ("q5", "a"): "q6", ("q6", "m"): "q7", ("q7", "m"): "q8",
    ("q8", "e"): "q9",  # programme
    ("q1", "a"): "q12", ("q12", "s"): "q13",  # pas
    ("q1", "o"): "q14", ("q14", "u"): "q15", ("q15", "r"): "q16",  # pour
    ("q0", "v"): "q93", ("q93", "a"): "q94", ("q94", "r"): "q95",
    ("q95", "i"): "q96", ("q96", "a"): "q97", ("q97", "b"): "q98",
    ("q98", "l"): "q99", ("q99", "e"): "q100",  # variable
    ("q0", "r"): "q17", ("q17", "e"): "q18", ("q18", "e"): "q19",
    ("q19", "l"): "q20",  # reel
    ("q18", "p"): "q21", ("q21", "e"): "q22", ("q22", "t"): "q23",
    ("q23", "e"): "q24", ("q24", "r"): "q25",  # repeter
    ("q0", "o"): "q60", ("q60", "u"): "q61",  # ou
    ("q0", "j"): "q75", ("q75", "u"): "q76", ("q76", "s"): "q77",
    ("q77", "q"): "q78", ("q78", "u"): "q79", ("q79", "'"): "q80",
    ("q80", "a"): "q81",  # jusqu'a
    ("q0", "a"): "q37",  # a
    ("q37", "l"): "q38", ("q38", "o"): "q39", ("q39", "r"): "q40",
    ("q40", "s"): "q41",  # alors
    ("q38", "l"): "q42", ("q42", "a"): "q43", ("q43", "n"): "q44",
    ("q44", "t"): "q45",  # allantde
    ("q7", "d"): "q101",
    ("q0", "e"): "q102",
    ("q0", "f"): "q53", ("q53", "a"): "q54", ("q54", "i"): "q55",
    ("q55", "r"): "q56", ("q56", "e"): "q57",  # faire
    ("q53", "i"): "q58", ("q58", "n"): "q59",  # fin
    ("q0", "c"): "q62", ("q62", "o"): "q63", ("q63", "n"): "q64",
    ("q64", "s"): "q65", ("q65", "t"): "q66", ("q66", "a"): "q67",
    ("q67", "n"): "q68", ("q68", "t"): "q69", ("q69", "e"): "q118",  # constante
    ("q0", "s"): "q70", ("q70", "i"): "q71",  # si
    ("q71", "n"): "q72", ("q72", "o"): "q73", ("q73", "n"): "q74",  # sinon
    ("q0", "t"): "q85", ("q85", "a"): "q86", ("q86", "n"): "q87",
    ("q87", "t"): "q88", ("q88", "q"): "q89", ("q89", "u"): "q90",
    ("q90", "e"): "q91",  # tantque
    ("q0", "m"): "q82", ("q82", "o"): "q83", ("q83", "d"): "q84",  # mod
    ("q0", "d"): "q46", ("q46", "i"): "q51", ("q51", "v"): "q52",  # div
    ("q46", "e"): "q47", ("q47", "b"): "q48", ("q48", "u"): "q49",
    ("q49", "t"): "q50",  # debut
    ("q0", "e"): "q30", ("q30", "t"): "q31",  # et
    ("q30", "n"): "q32", ("q32", "t"): "q33", ("q33", "i"): "q34",
    ("q34", "e"): "q35", ("q35", "r"): "q36",  # entier
    # SPECIAL CHARACTER
    ("q0", "-"): "q111",  # -
    ("q0", "+"): "q110",  # +
    ("q0", "*"): "q113",  # *
    ("q0", ":"): "q114",  # :
    ("q114", ":"): "q92",  # :=
    ("q0", ","): "q104",  # ,
    ("q0", ">"): "q105",  # >
    ("q105", "="): "q106",  # >=
    ("q0", "<"): "q107",  # <
    ("q107", "="): "q108",  # <=
    ("q107", ">"): "q112",  # <>
    ("q0", ";"): "q103",  # ;
    ("q0", "="): "q109",  # =
    ("q0", "."): "q115",  # .
}

# Add transitions for identifiers
for c in filtered_letters:
    KW_transition[("q0", c)] = "q10"

# States that can transition to identifier state on digit
identifier_states = ["q10", "q1", "q93", "q17", "q60", "q75", "q53", "q37", "q62", "q70", "q85", "q82", "q46", "q30"]
for d in digits:
    for state in identifier_states:
        KW_transition[(state, d)] = "q11"

for c in letters + digits:
    KW_transition[("q11", c)] = "q11"

# ============= Constant transitions ===========
for ch in digits:
    KW_transition[("q0", ch)] = "q26"

for ch in digits:
    KW_transition[("q26", ch)] = "q27"

for ch in digits:
    KW_transition[("q27", ch)] = "q27"

KW_transition[("q27", ".")] = "q28"

for ch in digits:
    KW_transition[("q28", ch)] = "q29"

for ch in digits:
    KW_transition[("q29", ch)] = "q29"

# ================== SCANNER FUNCTION ==================
def scan_code(input_string):
    """
    Perform lexical analysis on the input string.

    Args:
        input_string (str): The source code string to tokenize.

    Returns:
        list: A list of tuples (token_type, token_value) representing the tokens found.

    Behavior:
        Processes the input string character by character using a finite automaton.
        Recognizes keywords, identifiers, numbers, and special characters.
        Returns 'ERROR' tokens for unrecognized sequences.
    """
    tokens = []
    state = "q0"
    buffer = ""
    input_length = len(input_string)
    i = 0
    
    print(f"Scanning: '{input_string}'")
    print("-" * 50)
    
    while i < input_length:
        ch = input_string[i]
        
        # ======= Handle spaces =======
        if ch == " ":
            if buffer:
                if state in final_states:
                    tokens.append((final_states[state], buffer))
                    print(f"Token found: {final_states[state]} -> '{buffer}'")
                else:
                    tokens.append(("ERROR", buffer))
                    print(f"ERROR: '{buffer}'")
                buffer = ""
            state = "q0"
            i += 1
            continue
            
        # ======= Handle tabs and newlines =======
        if ch in ["\t", "\n", "\r"]:
            if buffer:
                if state in final_states:
                    tokens.append((final_states[state], buffer))
                    print(f"Token found: {final_states[state]} -> '{buffer}'")
                else:
                    tokens.append(("ERROR", buffer))
                    print(f"ERROR: '{buffer}'")
                buffer = ""
            state = "q0"
            i += 1
            continue
            
        # ======= Check transition table =======
        next_state = KW_transition.get((state, ch))
        
        if next_state is None:
            # No transition → error
            if buffer:
                if state in final_states:
                    tokens.append((final_states[state], buffer))
                    print(f"Token found: {final_states[state]} -> '{buffer}'")
                else:
                    tokens.append(("ERROR", buffer))
                    print(f"ERROR: '{buffer}'")
                buffer = ""
            
            # Handle single character errors
            if not ch.isspace():
                tokens.append(("ERROR", ch))
                print(f"ERROR: '{ch}'")
            
            state = "q0"
            i += 1
            continue
            
        # Successful transition
        buffer += ch
        state = next_state
        i += 1
        
    # Process last token
    if buffer:
        if state in final_states:
            tokens.append((final_states[state], buffer))
            print(f"Token found: {final_states[state]} -> '{buffer}'")
        else:
            tokens.append(("ERROR", buffer))
            print(f"ERROR: '{buffer}'")
            
    return tokens

# ================== MAIN EXECUTION ==================
def main():
    print("COMPILER SCANNER")
    print("=" * 50)
    
    while True:
        print("\nChoose an option:")
        print("1. Enter code manually")
        print("2. Read from file")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            input_string = input("\nEnter your code: ")
            if input_string.lower() == 'exit':
                break
                
            tokens = scan_code(input_string)
            
            # Save tokens to file
            with open("tokens.txt", "w") as f:
                for token_type, value in tokens:
                    f.write(f"({token_type}, '{value}')\n")
            
            print("\n" + "=" * 50)
            print("Scanning completed!")
            print(f"Total tokens found: {len(tokens)}")
            print("Tokens saved to tokens.txt")
            
        elif choice == "2":
            filename = input("Enter filename: ").strip()
            try:
                with open(filename, 'r') as f:
                    input_string = f.read()
                
                tokens = scan_code(input_string)
                
                # Save tokens to file
                with open("tokens.txt", "w") as f:
                    for token_type, value in tokens:
                        f.write(f"({token_type}, '{value}')\n")
                
                print("\n" + "=" * 50)
                print("Scanning completed!")
                print(f"Total tokens found: {len(tokens)}")
                print("Tokens saved to tokens.txt")
                
            except FileNotFoundError:
                print(f"Error: File '{filename}' not found!")
            except Exception as e:
                print(f"Error reading file: {e}")
                
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

# ================== TEST EXAMPLES ==================
def test_scanner():
    """Test the scanner with some example code"""
    test_cases = [
        "programme test;",
        "variable x = 123.45;",
        "si x > 10 alors faire y = x + 1;",
        "pour i de 1 jusqu'a 10 faire",
        "x = x * 2;",
        "fin pour",
        "a = b + c - d * e / f;",
        "tantque x <> 0 faire",
        "x = x - 1;",
        "fintantque"
    ]
    
    print("TESTING SCANNER WITH EXAMPLE CODE")
    print("=" * 50)
    
    for test in test_cases:
        print(f"\nTesting: '{test}'")
        tokens = scan_code(test)
        print(f"Result: {len(tokens)} tokens")
        for token in tokens:
            print(f"  {token}")

if __name__ == "__main__":
    # Run tests first
    test_scanner()
    
    # Then run main interactive loop
    print("\n" + "=" * 50)
    main()
