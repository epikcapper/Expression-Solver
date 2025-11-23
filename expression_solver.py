def expression_solver(a, b):
    return (a - b) + (a * b)

print("This is the expression solver for (a - b) + (a * b)!")
a = int(input("What is the value for a? "))
b = int(input("What is the value for b? "))
answer = expression_solver(a, b)
print("The answer is:", answer)