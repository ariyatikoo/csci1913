def get_max(*values):
    maximum = None

    for value in values:
        if maximum == None or value > maximum:
            maximum = value
    
    return maximum

if __name__ == "__main__":
    assert get_max(2, 0, -100, 100, 0, 2) == 100
    assert get_max(2, 0, float("inf"), 100, 0, 2) == float("inf")
    print("Passed all tests")