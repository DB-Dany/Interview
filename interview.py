class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def size(self):
        return len(self.items)

def check_balanced_brackets(s):
    stack = Stack()
    brackets = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.is_empty() or stack.pop() != brackets[char]:
                return "Несбалансированно"
    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"

# Ввод строки со скобками
brackets_string = input("Введите строку со скобками: ")

# Проверка и вывод результата
result = check_balanced_brackets(brackets_string)
print(result)