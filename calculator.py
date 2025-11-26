def calculate(a, b):
    print("Performing calculation in Branch 1")
    return a + b

if __name__ == "__main__":
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    print("Result:", calculate(x, y))