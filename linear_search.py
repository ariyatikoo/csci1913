def linear_search(list, value):
    for i in range(len(list)):
        if list[i] == value:
            return i

    return -1

if __name__ == "__main__":
    numbers = [10, 2, 4, 11, 5]
    print(linear_search(numbers, 4))
    print(linear_search(numbers, 9))
