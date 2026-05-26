def solve():
    num_types, total_length = map(int, input().split())

    #read each pipe 
    pipe_types = [tuple(map(int, input().split())) for pipe_index in range(num_types)]

    best_value = [[-1] * (total_length + 1) for i in range(num_types + 1)]

    for type_index in range(num_types + 1):
        best_value[type_index][0] = 0
    
    for type_index in range(1, num_types + 1):
        pipe_length, pipe_value = pipe_types[type_index -1]
        for length in range(total_length + 1):
            #option 1
            best_value[type_index][length] = best_value[type_index - 1][length]

            #option 2
            if length >= pipe_length and best_value[type_index][length - pipe_length] != -1:
                best_value[type_index][length] = max(
                    best_value[type_index][length], best_value[type_index][length - pipe_length] + pipe_value
                )

    reachable_value = [v for v in best_value[num_types] if v != -1]
    best_result = max(0, max(reachable_value))
    print(best_result)
    

solve()

"""
a. Line 2 would read number of pipe types and total pipe length
b. Line 5 would read each pipe type as (length, value) on its own line
c. lines 9-10 would be the base case where length 0 is always reachable with the value of 0
d. line 7 builds a 2-d dynamic programming table where it's initialized to
-1 (indicating unreachable), rows would be pipe types (0 to nums_type), 
and the columns would be the length from (0 to total_length)
e. The next for loop would be would fill the table row by row, one pipe at a time. 
Option 1 in the nested for loop would skip the current pipe type: inheriting from previous
row. 
f. option 2 would cut one more pipe of the current type. this would also read
from the SAME row to allow unlimited reuse. This is only valid if the legnth is reachable after removing
one pipe.
g.The answer would be the best value across all reachable lengths in the final row (leftover pipe
is discarded, so lengths below total_length are valid)

Challenge question: The difference between the 2d for question 1 and question 2 would be
having the item sizes be used to store a list with a mapy of the item sizes whereas 
the pipe types would be used to store a tuple.
"""