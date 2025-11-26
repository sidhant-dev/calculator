def calculate(a, b):
    print("Performing calculation...")
    print("Inputs:", a, b)
    return a + b


if __name__ == "__main__":
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    print("Result:", calculate(x, y))