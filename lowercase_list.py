def lowercase_list(my_list):
    for i in range(len(my_list)):
        my_list[i] = my_list[i].lower()
    
    return my_list

if __name__ == "__main__":
    fruit = ["APPLE", "BANANA", "PEAR"]
    lowercase_list(fruit)
    assert fruit == ["apple", "banana", "pear"]
    print("Passed all tests")
        