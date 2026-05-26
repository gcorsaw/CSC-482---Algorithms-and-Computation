class Solution(object):
    def isIdealPermutation(self, nums):
        # In order to run in O(n) time we have to iterate the array itself only one time and not have any nested loops.
        # By using enumerate we can check the value against it's index and use the index as a reference to check for
        # local inversions (or the lack of a local inversion). 
        for index, value in enumerate(nums):
            if index > value: #value is an inversion, this is never true at 0 because we always have positive numbers
                if index - value > 1: # Global inversion by more than one
                    return False
                elif index - value == 1: # Off by one
                    # Safe to use index - 1 because index will never be zero
                    if nums[index-1] <= value: 
                        # This is a global inversion due to the previous check
                        # but not a local inversion if the previous value and
                        # this value are ordered
                        return False
        return True