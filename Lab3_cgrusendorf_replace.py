""" 
Camping List part 3
Caleb Grusendorf
This code replaces one item in the previously created 10 item list.
9/12/2025
"""

from Lab3_cgrusendorf_add import New_list as List_v2
from Lab3_list import supplies as List_v1

def List2():
    temp_list = List_v2()
    temp_list[9] = "binoculars"
    return temp_list

Packed = List2()
print(Packed)