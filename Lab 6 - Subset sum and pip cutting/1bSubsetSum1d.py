def solve():
    #reads the number of items and the target sum
    num_items, target = map(int, input().split())
    
    #read all item sizes from a single separated line
    item_sizes = list(map(int, input().split()))

    reachable = [False] * (target + 1)
    reachable[0] = True

    for item_index in range(num_items):
        current_size = item_sizes[item_index]
        for capacity in range(target, current_size - 1, -1):
            reachable[capacity] = reachable[capacity] or reachable[capacity - current_size]
    
    if reachable[target]:
        print("true")
    else:
        print("false")

solve()

"""
a. Line 8 creates a 1-d dynamic programming array. This will return true if and only if the capacity is
achievable. this would indicate that the combination of num_items would add up to the exact subset sum.

b. base case would be the sum of 0 is always reachable (it takes no items)

c. the first for loop would process one item at a time and the current size would be storing
the item_sizes with the item index at that position. The inner for loop would check to see
if the capacity is in range of the target (where to start), current_size-1 
(where to stop and it's not inclusive), the -1 would indicate the step 
(counts down by 1 each time)

d. the inner for loop would ensure that the reachable[capacity] is being read prior to it being
updated, this guarantees that the current item is not counted twice.

e. the condition statement outside of the for loop (lines 16-19) would have the answer be
'assigned' to 'target' after all of the items were processed.

"""