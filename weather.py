# Template file for Lab03 -- weather. By Peter Wang and Daniel Kluver
# Additions made by: Ariya Tikoo (no lab partners)

# Import Statements
import csv  # imported for DictReader
import math  # imported for


# provided functions -- one handles some tedious loading details, and the other can help make sure you know what you're
# working with -- it's worth reading both carefully, and trying to learn from what you're seeing.


def load(filename):
    """load the CSV file by name, return list of dictionaries, each dictionary describes one row. of the file"""
    reader = csv.DictReader(
        open(filename), dialect="excel", skipinitialspace=True
    )
    return list(reader)


# provided function
def min_min_temp(file_list):
    """The input is a list of dictionaries like would be returned by the load function. The output is the minimum temperature
    observed in the dataset. We are tacitly assuming that the min temperature for a day is always below the max temperature
    """
    min_temp = math.inf
    for row in file_list:
        row_min_temp = float(row["Min_Temperature"])
        if row_min_temp < min_temp:
            min_temp = row_min_temp
    return min_temp

"""
Ariya's code below.
"""


def F_to_C(f_temp):
    """ Converts a temperature in Farenheit to Celsius. """
    c_temp = 5 * (f_temp - 32) / 9
    return c_temp
    
def F_to_C_file(file_list):
    """ Using the F_to_C function, converts each column in CSV with farenheit values in string form to to celsius values in float form. """
    for row in file_list:
        row["Max_Temperature"] = F_to_C(float(row["Max_Temperature"]))
        row["Min_Temperature"] = F_to_C(float(row["Min_Temperature"]))


def clean(file_list, column):
    """ Returns a new list where special values have been removed. """
    special_values = ["T", "M", "S", "A", ""]
    clean_list = []
    for row in file_list:
        if row[column] not in special_values:
            clean_list.append(row)
    return clean_list

def average(file_list, column):
    " Returns the average of the cleaned data or returns 0.0 if the list is empty. "
    clean_data = clean(file_list, column)
    if not clean_data:
        return 0.0
    
    total = 0.0
    for row in clean_data:
        total += float(row[column])

    average = total/len(clean_data)    
    return average

def total_rain_by_year(file_list):
    """ Returns a dictionary that details how much it rained total (value) for a given year (key). """
    clean_data = clean(file_list, "Precipitation")
    total_rain = {}

    for row in clean_data:
        year = int(row["Date"][:4])
        rain = float(row["Precipitation"])
    
        if year in total_rain:
            total_rain[year] += rain
        else:
            total_rain[year] = rain
    
    return total_rain


