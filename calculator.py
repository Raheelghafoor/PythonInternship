class Calculator:
    def __init__(self, num1=0, num2=0, opr="+"):
        self.num1 = num1
        self.num2 = num2
        self.opr = opr

    def add_func(self):
        return self.num1 + self.num2

    def subtract_func(self):
        return self.num1 - self.num2

    def multiply_func(self):
        return self.num1 * self.num2

    def divide_func(self):
        if self.num2 == 0:
            return "Error! Number cannot be divided by 0!"
        return self.num1 / self.num2

    def run(self):
        self.num1 = int(input("Enter your first number: "))
        self.num2 = int(input("Enter your second number: "))

        self.opr = input("Enter your operator (+, -, *, /): ")
        while self.opr not in ["+", "-", "*", "/"]:
            print("Invalid operator! Use only +, -, *, /")
            self.opr = input("Enter your operator again: ")

        if self.opr == "+":
            print(self.add_func())
        elif self.opr == "-":
            print(self.subtract_func())
        elif self.opr == "*":
            print(self.multiply_func())
        elif self.opr == "/":
            print(self.divide_func())
