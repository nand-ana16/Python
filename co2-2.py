#2.Generate first n numbers in the Fibonacci series using a user defined function.

def fibonacci(n):
    a, b = 0, 1
    print("Fibonacci Series:")
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
n = int(input("Enter the limit: "))
fibonacci(n)

