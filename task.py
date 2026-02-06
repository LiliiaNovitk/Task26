# ---ЗАЛІК---
"""Новіткевич Лілія 
Група КН-32"""

# ---ЗАВДАННЯ---
"""
Створити клас ConsonantCounter, який:

    1. Приймає в конструкторі рядок
    2. Має метод count(), який підраховує кількість приголосних букв (всі букви крім a, e, i, o, u)
    3. Має property consonant_count, яка повертає кількість приголосних"""

# ---SYSTEM PROMT---
"""
    1.Створи код згідно завдання
    2. Додай рядок вводу тексту користувачем
    3. Зроби код повторюваним  
    
"""

class ConsonantCounter:
    def __init__(self, text: str):
        self.text = text
        self._consonant_count = None

    def count(self) -> int:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        self._consonant_count = sum(
            1 for char in self.text.lower()
            if char.isalpha() and char not in vowels
        )
        return self._consonant_count

    @property
    def consonant_count(self) -> int:
        if self._consonant_count is None:
            return self.count()
        return self._consonant_count
    
while True:
    text = input("Введіть слово або речення (або 'exit' для виходу): ")

    if text.lower() == 'exit':
        print("Програма завершена.")
        break  # вихід з циклу

    counter = ConsonantCounter(text)
    print(f"Кількість приголосних: {counter.consonant_count}\n")