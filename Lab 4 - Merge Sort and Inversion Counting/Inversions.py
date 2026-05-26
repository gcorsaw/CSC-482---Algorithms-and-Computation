class Solution(object):
    def isIdealPermutation(self, nums):
        """Return True if number of global inversions equals number of local inversions.

        This implementation counts global inversions using a mergesort-based
        inversion counting algorithm (O(n log n)) and counts local inversions
        (adjacent inversions) in O(n), then compares the two counts.
        """
        # count local inversions (adjacent pairs)
        # local inversions are pairs of indices (i, i+1) where nums[i] > nums[i+1]
        nums_list = len(nums) 
        #store the length of the input list nums in a variable named nums_list. 
        #this is used to determine the number of elements in the list, which is 
        #necessary for iterating through it and counting local inversions.
        
        local = 0
        #the for loop iterates through the list nums from 
        #index 0 to nums_list - 1 (inclusive) to count local inversions.
        for i in range(nums_list - 1): #This would be a time complexity of O(N)
            if nums[i] > nums[i + 1]: 
                #this condition checks if the current element nums[i] is greater 
                # than the next element nums[i + 1].
                local += 1

        # mergesort-based inversion count to count global inversions
        def merge_count(arr): #time complexity of O(n log n)
            m = len(arr)
            if m <= 1:
                return arr, 0
            mid = m // 2
            left, count_1 = merge_count(arr[:mid]) #time complexity of O(log n)
            #left and count_1 will be returned as a tuple from the recursive call to merge_count with the left half of the array (arr[:mid]). 
            #the arr[:mid] creates a new list containing the first half of the original array, which is passed to the recursive call of merge_count. 
            #the result is a tuple where the first element is the sorted left half and the second element is the count of inversions in that half. this utilizes tuple slicing
         
            right, count_2 = merge_count(arr[mid:]) #time complexity of O(log n)
            #recursively count inversions in the right half and store in count_2. 
            #the arr[mid:] creates a new list containing the second half of the original array, 
            #which is passed to the recursive call of merge_count. the result is a tuple where 
            #the first element is the sorted right half and the second element
            #is the count of inversions in that half.
            merged = [] #initialize an empty list named merged to store the merged and sorted elements from the left and right halves of the array.
            i = 0 # initializes an index i for iterating through the left half of the array.
            j = 0 #initializes an index named j for iteratring through the right half of the array
            inversion = 0
            while i < len(left) and j < len(right): #Time complexity is: O(n)
                #this while loop continues as long as there are elements in both 
                #the left and right halves to compare and merge.
                if left[i] <= right[j]: 
                #this condition checks if the current element in the left half (left[i]) is less than or equal to the current element in the right half (right[j]).
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1 #this line increments the index j to move to the next element in the right half after appending right[j] to the merged list.
                    inversion += len(left) - i 
                    #this line counts the number of inversions found when an element 
                    #from the right half is smaller than an element from the left half.
            if i < len(left): 
                #this condition checks if there are any remaining elements 
                #in the left half after the while loop has finished processing.
                merged.extend(left[i:]) 
                '''
                merged.extend(left[i:]) appends the remaining elements of the left half
                to the merged list if there are any left after the while loop. 
                this is necessary because the while loop only processes elements 
                until one of the halves is fully traversed. if there are remaining
                elements in the left half, they are already in sorted order 
                and can be directly added to the merged list. the right[j:] will be 
                handled similarly after the loop.
                '''
                
            if j < len(right): #this condition checks if there are any remaining elements in the right half after the while loop has finished processing.
                merged.extend(right[j:])
            return merged, count_1 + count_2 + inversion # this line returns a tuple containing the merged and sorted array, and the total count of inversions.
        '''
        the merged, count_1(the sorted left half) + count_2 (sorted right half)+ inversion (is the total amount of 
        inversions found during the merge step) and this would return a tuple where
        merged is the complete sorted array and the second element is the total 
        count of inversions in the original array. in this way, the algorithm counts
        global inversions efficiently while sorting the array.
        '''

        global_inversion = merge_count(nums)[1] 
        #global inversions would be counted using the merge_count function, which
        #returns a tuple where the second element (index 1) is the count of global inversions.
        return global_inversion == local 
        # compare global and local inversion counts 
        #and if they are equal, return True, otherwise return False.

        #This overall time complexity is: 