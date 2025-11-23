def check_brackets(text):
    stack = []
    pairs = {")":"(","]":"[","}":"{"}
    
    
    for char in text:
        if char in "([{":
            stack.append(char)
        
        elif char in ")]}":
            if not stack:
                return "Несеметрично"
            
            last = stack.pop()
            if pairs[char] != last:
                return "Несеметрично"

    if not stack:
        return "Симетрично"

    else:
        return "Несеметрично"


text = input("Введіть рядок: ")
print(check_brackets(text))