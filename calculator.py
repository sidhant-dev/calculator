def calculate(a, b):
    # This line will be modified differently in two branches
    return a + b

if __name__ == "__main__":
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))
    print("Result:", calculate(x, y))