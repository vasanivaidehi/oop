#same method name but different argument

class Calculator:
    def add(self, *args):
        return sum(args)

calc = Calculator()
print(calc.add(5, 10))  
print(calc.add(5, 10, 20, 30))