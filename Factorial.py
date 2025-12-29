def fn(n):
    factorial = 1
    while n >= 1:
        factorial *= n
        n -= 1
    return factorial

num = int(input("Enter a number: "))
fn(num)
print(f"the factorial of {num} is: {fn(num)} ")

