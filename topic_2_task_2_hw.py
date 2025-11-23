from collections import deque

def is_palindrome(text):
    text = text.replace(" ", "").lower()
    char = deque(text)
    
    
    while len(char) > 1:
        left = char.popleft()
        right = char.pop()

        if left != right:
            return False
    
    
    return True


text = input("Введіть рядок: ")

if is_palindrome(text):
    print("Це паліндром")
else:
    print("Це НЕ паліндром")