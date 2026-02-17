def absolute(n):
    if (n >= 0):
        return n
    else:
        return n*-1

if __name__ == "__main__":
    assert absolute(4) == 4
    assert absolute(-4) == 4
    assert absolute(0) == 0
    print("All tests passed.")

    import test
