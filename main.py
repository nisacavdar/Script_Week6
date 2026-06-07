class Calculator:
    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2
        self.memory = []

    def sum(self):
        result=self.num1+self.num2
        self.memory.append(result)
        print(result)

    def multiple(self):
        result=self.num1*self.num2
        self.memory.append(result)
        print(result)

    def table(self,number2):
        for number in range(10):
            print(f"{number+1}*{number2} = {(number+1) * number2 } \n")


