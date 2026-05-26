class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:  

        def select(array, target_index):
            #if the length of the array is equal to 1, return that element
            if len(array) == 1:
                return array[0]
            
            #creates an array for the median groups
            median_groups = []

            """
            for every 'i' in range of the length of the array where we start
            at index 0 and iterate by 5 each time. If i is indeed in range,
            then we would sort the the array and store it into the group variable.
            In order to find the median of each group, the use of the a sorted
            array being floor divided by 2 will utilized. The pivot variable is
            created as a way to store a single value representing the median of
            medians (by using the length of the median groups array floor divided
            by 2). The smaller, equal, and larger variables are created in order 
            to find the numbers that are in the array if num is either less than, 
            equal, or greater than the pivot point. The last condition block is 
            used to check if our target index falls within each bucket. If so, 
            then return the smaller array and the target index. If the target 
            index, is less than the sum of the length for the smaller array and
            the equal array. if that is true, then return the pivot point. 
            Otherwise, return the larger array with the target index re-indexed 
            relative to the start of the larger bucket by subtracting the lengths
            of the smaller and equal arrays.we would then return the select of 
            nums array and the length of the nums array - k in order to create 
            an index conversion between select and findKthLargest
            """

            for i in range(0, len(array), 5):
                group = sorted(array[i:i + 5])
                median_groups.append(group[len(group) // 2])

            pivot = select(median_groups, len(median_groups) // 2)

            smaller = [num for num in array if num < pivot]
            equal = [num for num in array if num == pivot]
            larger = [num for num in array if num > pivot]

            if target_index < len(smaller):
                return select(smaller, target_index)
            elif target_index < len(smaller) + len(equal):
                return pivot
            else:
                return select(larger, target_index - len(smaller) - len(equal))

        return select(nums, len(nums) - k)