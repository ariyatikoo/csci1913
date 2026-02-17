def check_isbn13(isbn):
    str_isbn = str(isbn)

    if isbn < 0 or len(str_isbn) > 13:
        return False

    sumodd = 0
    sumeven = 0

    for pos in range(len(str_isbn)):
        if (pos + 1) % 2 != 0:
            sumodd += int(str_isbn[pos])
        else:
            sumeven += int(str_isbn[pos])
    
    total = sumodd + 3 * sumeven 

    if total % 10 == 0:
        return True
    else:
        return False
    

def make_isbn13(number):
    digit = 0
    while digit < 10 and len(str(number)) < 14:
        valid_num = str(number) + str(digit)
        if (check_isbn13(int(valid_num))):
            return int(valid_num)
        else:
            digit += 1
    return -1

if __name__ == "__main__":
    # valid test cases
    print(check_isbn13(9780306406157))
    print(make_isbn13(4))
    print(make_isbn13(7))
    # faulty test cases
    print(check_isbn13(-9780306406157))
    print(check_isbn13(97803064061579678))
    print(make_isbn13(97803064061579678))
    print(make_isbn13(-7))
    print(check_isbn13(978030640615007))
   