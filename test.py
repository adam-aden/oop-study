from abc import ABC, abstractmethod

data = []

class User(ABC):
    @abstractmethod
    def bmi(self):
        pass

class Bmi_thinking(User):
    def __init__(self, weight, height):
        self.weight = float(input("Enter your weight(kg): "))
        self.height = float(input("Enter your height(cm): "))

    def bmi(self):
        return round(self.weight / (self.height / 100) ** 2, 2)

    def bmi_category(self):
        bmi_value = self.bmi()
        if bmi_value < 18.5:
            return "Underweight"
        elif bmi_value < 24.9:
            return "Normal weight"
        elif bmi_value < 29.9:
            return "Overweight"
        else:
            return "Obesity"

user_input = Bmi_thinking(0, 0)
print("___________________________________________")
print(user_input.bmi())
print(user_input.bmi_category())
print("-------------------------------------------")
