class Cat:
    species = "Felis catus"
    legs = 4

    def __init__(self, name: str, age: int, color: str, weight: float, is_hungry: bool):
        self.name = name
        self.age = age
        self.color = color
        self.weight = weight
        self.is_hungry = is_hungry
        self.energy = 100

    def __str__(self):
        """Магический метод - что показывать при print(кот)"""
        hungry_status = "голоден" if self.is_hungry else "сыт"
        return f"Кот {self.name}, {self.age} лет, {self.color}, {hungry_status}"

    def meow(self):
        """Кот мяукает"""
        if self.energy >= 10:
            print(f"{self.name}: Мяу!")
            self.energy -= 10
        else:
            print(f"{self.name} слишком устал мяукать")

    def eat(self):
        """Кот ест"""
        if self.is_hungry:
            print(f"{self.name} поел и стал сытым")
            self.is_hungry = False
            self.energy = 100
        else:
            print(f"{self.name} не голоден")

    def sleep(self):
        """Кот спит"""
        print(f"{self.name} спит...")
        self.energy = 100
        self.is_hungry = True  # проснётся голодным

    def play(self):
        """Кот играет"""
        if self.energy >= 30:
            print(f"{self.name} играет с клубком")
            self.energy -= 30
            self.is_hungry = True
        else:
            print(f"{self.name} устал, хочет спать")


print("=== НАШИ КОТЫ ===\n")

cat1 = Cat("Барсик", 3, "рыжий", 4.5, True)
cat2 = Cat("Мурка", 2, "серая", 3.8, False)
cat3 = Cat("Снежок", 1, "белый", 3.2, True)

# Выводим информацию о котах
print("Информация о котах:")
print(cat1)
print(cat2)
print(cat3)
print()

# Играем с Барсиком
print("--- Барсик ---")
cat1.meow()
cat1.play()
cat1.play()
cat1.play()  # устанет
cat1.sleep()
cat1.eat()
print()

print("--- Мурка ---")
cat2.eat()  # не голодна
cat2.play()
cat2.meow()
print(cat2)  # смотрим статус
print()

print("--- Информация о котах ---")
print(f"Вид всех котов: {cat1.species}")
print(f"У всех котов {cat2.legs} лапы")
print(f"Атрибут класса можно вызвать и так: {Cat.species}")