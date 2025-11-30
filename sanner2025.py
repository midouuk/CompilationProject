'''import re 
keywords = {
    'programme','constante','variable','entier','reel'
    ,'debut','fin','ou','div','mod','et','si','alors','sinon'
    ,'tantque','faire','repeter',"jusqua",'pour','allantde',
    'a','pas'
}'''
def create_token(type_name,value,line_num):
    return{'type':type_name,'value':value,'line':line_num}
keywords = {
    'programme' : 'keyword','constante' : 'keyword',
    'variable' : 'keyword','entier' : 'keyword',
    'reel' : 'keyword','debut' : 'keyword','fin' : 'keyword',
    'ou' : 'keyword','div' : 'keyword','mod' : 'keyword',
    'et' : 'keyword','si' : 'keyword','alors' : 'keyword',
    'sinon' : 'keyword','tantque' : 'keyword',
    'faire' : 'keyword','repeter' : 'keyword',
    'jusqua' : 'keyword','pour' : 'keyword',
    'allantde' : 'keyword','a' : 'keyword','pas' : 'keyword'
}

single_symbols = '.,;+-*/()[]'

def is_letter(char):
    return 'a' <= char.lower() <= 'z'

def is_digit(char):
    return char.isdigit()

def scanner2025(source_code):
    tokens = []
    i = 0
    line = 1

    while i < len(source_code):
        char = source_code[i]
        start_i = i
        #space
        if char.isspace():
            if char == '\n':
                line += 1
            i += 1 
            continue
        #identifier or keyword
        elif is_letter(char):
            i += 1
            while i < len(source_code) and (is_letter(source_code[i]) or is_digit(source_code[i])):
                i += 1
            value = source_code[start_i:i]
            token_type = keywords.get(value.lower(), 'identifier')
            tokens.append(create_token(token_type,value,line))
        #number 
        elif is_digit(char):
            i += 1
            #Integer part
            while i < len(source_code) and is_digit(source_code[i]):
                i += 1
            #Fractional part
            if i < len(source_code) and source_code[i] == '.':
                i += 1
                while i < len(source_code) and is_digit(source_code[i]):
                    i += 1
            value = source_code[start_i:i]
            tokens.append(create_token('number',value,line))
        #symbols
        elif char in ':=<>':
            i +=1
            value = char
            next_char = source_code[i] if i < len(source_code) else ''

            if (char == ':' and next_char == '=') or\
            (char == '<' and next_char in ('=','>')) or\
            (char == '>' and next_char == '='):
                value = source_code[start_i:i+1] 
                i += 1
                tokens.append(create_token('symbol',value,line))
            else:
                tokens.append(create_token('symbol',char,line))
        #symbols
        elif char in single_symbols:
            i += 1
            tokens.append(create_token('symbol',char,line))
        #Error
        else:
            print(f"Lexical Error : unexpected character '{char}' at line {line}")
            i += 1
    
    return tokens
    

sample_code = """
programme Calcul;
variable total, count : entier;
debut
   total := 10 + count;
   si total >= 50 alors
   fin.
"""

tokens_list = scanner2025(sample_code)

print("\n      --- TOKEN SEQUENCE ---")
print(f"{'TYPE':<10} | {'VALUE':<15} | {'LINE':<5}")
print("-" * 35)
for t in tokens_list:
    print(f"{t['type']:<10} | {t['value']:<15} | {t['line']:<5}")