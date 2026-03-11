import math

def сложение(a, b):
    return a + b
def вычитание(a, b):
    return a - b
def умножение(a, b):
    return a * b
def деление(a, b):
    if b == 0:
        raise ValueError("Ошибка: деление на ноль!")
    return a / b

def степень(a, b):
    return a ** b

def факториал(n):
    if not isinstance(n, int):
        raise TypeError("Факториал можно вычислить только для целого числа")
    if n < 0:
        raise ValueError("Факториал отрицательного числа не существует")
    if n == 0:
        return 1

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def корень(x):
    if x < 0:
        raise ValueError("Корень из отрицательного числа не вычисляется")
    return math.sqrt(x)

def среднее_арифметическое(numbers):
    if not numbers:
        raise ValueError("Список чисел пуст")
    return sum(numbers) / len(numbers)

print("=== КАЛЬКУЛЯТОР ===")
print("1. Сложение")
print("2. Вычитание")
print("3. Умножение")
print("4. Деление")
print("5. Возведение в степень")
print("6. Факториал")
print("7. Квадратный корень")
print("8. Среднее арифметическое")
print("Для выхода введите 'выход'")

while True:
    print("\n" + "-" * 30)

    # Выбор операции
    выбор = input("Выберите операцию (1-8): ")

    if выбор.lower() == "выход":
        print("До свидания!")
        break

    try:
        if выбор == "1":
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
            результат = сложение(a, b)
            print(f"Результат: {a} + {b} = {результат}")

        elif выбор == "2":
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
            результат = вычитание(a, b)
            print(f"Результат: {a} - {b} = {результат}")

        elif выбор == "3":
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
            результат = умножение(a, b)
            print(f"Результат: {a} * {b} = {результат}")

        elif выбор == "4":
            a = float(input("Введите делимое: "))
            b = float(input("Введите делитель: "))
            результат = деление(a, b)
            print(f"Результат: {a} / {b} = {результат}")

        elif выбор == "5":
            a = float(input("Введите число: "))
            b = float(input("Введите степень: "))
            результат = степень(a, b)
            print(f"Результат: {a} ^ {b} = {результат}")

        elif выбор == "6":
            n = int(input("Введите целое число: "))
            результат = факториал(n)
            print(f"Результат: {n}! = {результат}")

        elif выбор == "7":
            x = float(input("Введите число: "))
            результат = корень(x)
            print(f"Результат: √{x} = {результат}")

        elif выбор == "8":
            числа = input("Введите числа через пробел: ").split()
            числа = [float(x) for x in числа]
            результат = среднее_арифметическое(числа)
            print(f"Результат: среднее = {результат}")

        else:
            print("Неверный выбор. Попробуйте снова.")

    except ValueError as e:
        print(f"Ошибка: {e}")
    except TypeError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")