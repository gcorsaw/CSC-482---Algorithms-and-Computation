def solve():
    num_types, total_length = map(int, input().split())
    pipe_types = [tuple(map(int, input().split())) for pipe_index in range(num_types)]

    best_value = [-1] * (total_length + 1)
    best_value[0] = 0

    for type_index in range(num_types):
        pipe_length, pipe_value = pipe_types[type_index]

        for length in range(pipe_length, total_length + 1):
            if best_value[length - pipe_length] != -1:
                best_value [length] = max(best_value[length], 
                                          best_value[length - pipe_length] + 
                                          pipe_value
                                        )
    reachable_values = [value for value in best_value if value != -1]
    best_result = max(0, max(reachable_values))
    print(best_result)

solve()

"""
a. line 2 would read number of pipe types and total pipe length. Line 3 would read each pipe type 
as (length, value) on its own line
b. Line 6 is the base case where length 0 is always reachable with the value of 0
c. line 5 is the declaration of a 1-dimensional array where the best_valuer[length] is the max sale
value for exactly 'length'. It's initialized to -1 (unreachable) for all lengths except 0.
d. The first for loop processes one pipe type at a time the inner for loop would iterate left to right
to allow for unlimited reuse: reading best_value[length - pipe_length] after it has been updated,
indicating that the current pipe type can contribute multiple times.
e. Lines 17-19 would indicate that the best value is across all reachable lengths
(leftover pipe is discarded, so lengths below total_length are valid) It would then print the
best result.


"""