def recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * recursive(n-1)

def iterative(n):
    f = 1
    for i in range(1, n+1):
        f *= i
    return f

n = 5
print("Recursive Factorial:", recursive(n))
print("Iterative Factorial:", iterative(n))
        
