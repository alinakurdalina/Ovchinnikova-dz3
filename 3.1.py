from typing import List, Union

def multiply_list(elements: List[Union[int, float]], multiplier: Union[int, float] = 2) -> List[Union[int, float]]:
    """
    Функция умножает каждый элемент списка на заданный множитель.

    Args:
        elements: Список чисел (int или float)
        multiplier: Множитель (по умолчанию 2)

    Returns:
        Новый список с умноженными элементами
    """
    return [element * multiplier for element in elements]
def main():
    numbers_input = input("Введите список чисел через пробел: ")
    multiplier_input = input("Введите множитель (по умолчанию 2): ")
    numbers = [float(x) if '.' in x else int(x) for x in numbers_input.split()]
    if multiplier_input.strip():
        multiplier = float(multiplier_input) if '.' in multiplier_input else int(multiplier_input)
    else:
        multiplier = 2
    result_function = multiply_list(numbers, multiplier)
    print(f"Результат (функция): {result_function}")
    result_lambda = list(map(lambda x: x * multiplier, numbers))
    print(f"Результат (лямбда-функция): {result_lambda}")

if __name__ == "__main__":
    main()
