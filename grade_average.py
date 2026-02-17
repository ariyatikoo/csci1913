def calculate_class_average(gradebook):
    total = 0
    for grade in gradebook:
        total += sum(grade)/len(grade)
    
    average = round(total/len(gradebook), 2)
    return average

if __name__ == "__main__":
    gradebook = [
    [85, 92, 78, 90], # Student 1's grades
    [88, 76, 95, 82], # Student 2's grades  
    [90, 87, 93, 89], # Student 3's grades
    [72, 68, 84, 79]  # Student 4's grades
    ]
    assert calculate_class_average(gradebook) == 84.25
    print("Passed all tests.")