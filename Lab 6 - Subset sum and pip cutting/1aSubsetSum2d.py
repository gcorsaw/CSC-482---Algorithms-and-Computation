def solve():
    #read the number of items and target sum
    num_items, target = map(int, input().split())
    #read all item sizes from a single space-separated line using the input().split()
    item_sizes = list(map(int, input().split()))

    reachable = [[False] * (target + 1) for i in range(num_items + 1)]

    for item_index in range(num_items + 1):
        reachable[item_index][0] = True
 
    for item_index in range(1, num_items + 1):
        current_size = item_sizes[item_index - 1]
        for capacity in range(target + 1):
            reachable[item_index][capacity] = reachable[item_index - 1][capacity]
            if capacity >= current_size:
                reachable[item_index][capacity] = (
                    reachable[item_index][capacity] or 
                    reachable[item_index - 1][capacity - current_size]
                )

    if reachable[num_items][target]:
        print("true")
    else:
        print("false")

solve()
"""
a. Time Complexity: O(mW) --> two nested loops; m would be representative of the 
number of items and w would be the target sum. The Space complexity is: 


b. On line 8, reachable is creating a 2-d dynamic programming table and this is initallized to false.
The rows would be epresented by the variable of num_items (0 to num_items) and 
columns would be represented by the variable names target and it would be (0 to target)

c. For creating a table, the variables would be indicative of the column and row
that is going to be the place holder. As mentioned in b, num_items would be indicative
of the row and target would be indicative of the columns. 
(Link: https://www.geeksforgeeks.org/python/python-using-2d-arrays-lists-the-right-way/)
(Link #2: https://www.geeksforgeeks.org/python/take-matrix-input-from-user-in-python/)

d. In the first loop, this would be the base case. This is to ensure that the sum of 0 is
always reachable, this would take no items. The next for loop would fill the table rows
one at a time. The current size would be the be the size of current item. The nested for loop
would be the first option where it would skip the current item and inherit the value
from the previous row. This would only occur if we don't decide to use the current 
item (answer would be the same if item never existed, in that case we would just
use the answer from the row above)

e. For the if statement, we would take the current item it it fits and use the previous
row as a way to enforce the use-at-most-once (refer to problem 1 in the lab pdf)

f. The answer would be in the bottom-right corner of the table. 
"""