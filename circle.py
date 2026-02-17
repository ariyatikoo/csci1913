def circle_area (radius):
    pi = 3.1415
    area = pi * radius ** (2)
    return area

if __name__ == "__main__": ## main function
    #asserts are tests
    assert circle_area(7) == 153.9335
    assert circle_area(4) == 50.264
    assert circle_area(10) == 314.15000000000003
    print("Passed all tests.")