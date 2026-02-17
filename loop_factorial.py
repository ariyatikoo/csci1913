def factorial(int):
    factorial = 1
    for i in range(int):
        factorial = factorial * (i+1)
    
    return factorial

if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial (5) == 120
    print("Success!")