from collections import deque
def is_palindrome(s: str) -> bool:
    # Очищуємо рядок: прибираємо пробіли, приводимо до нижнього регістру
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
    
    dq = deque(cleaned)
    
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True
# Приклади використання
test_strings = [
    "Аргентина манит негра",
    "Hello",
    "А роза упала на лапу Азора",
    "12321",
    "Test string"
]
for s in test_strings:
    result = is_palindrome(s)
    print(f"'{s}' -> Паліндром: {result}")