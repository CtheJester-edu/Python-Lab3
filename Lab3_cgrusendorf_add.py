""" 
Camping List part 2
Caleb Grusendorf
This code adds 5 new items to the previously created 10 item list.
9/8/2025
"""
from Lab3_list import supplies as List
def New_list():
    In_car = List()
    In_car.append("brother")
    In_car.append("water filter")
    In_car.append("towels")
    In_car.append("phone charger")
    In_car.append("maps")
    return In_car

needed = New_list()
print(needed)