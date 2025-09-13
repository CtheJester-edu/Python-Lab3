""" 
Camping List part 4
Caleb Grusendorf
This code removes one item in the previously created 10 item list.
9/12/2025
"""

from Lab3_cgrusendorf_replace import List2 as List_v3
from Lab3_cgrusendorf_add import New_list as List_v2
from Lab3_list import supplies as List_v1

def List3():
    temp_list = List_v3()
    del temp_list[9] 
    return temp_list

Packed = List3()
print(Packed)