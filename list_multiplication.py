def multiply_items(my_list, n):
    new_list = []
    for item in my_list:
        new_list += [item] * n
    
    return new_list

if __name__ == "__main__":
    things = ["apple", 3, 4.0]
    assert multiply_items(things, 3) == ["apple", "apple", "apple", 3, 3, 3, 4.0, 4.0, 4.0]
    print("Passed all tests.")