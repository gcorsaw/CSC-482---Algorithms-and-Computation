class Solution(object):
    #Problem 435 on LeetCode
    def eraseOverlapIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        intervals.sort(key=lambda x: x[1])
        count = 0
        ending_count = float('-inf')
        
        for starting_point, ending_point in intervals:
            if starting_point >= ending_count:
                count += 1
                ending_count = ending_point
        
        return len(intervals) - count

"""
a. intervals.sort will sort the intervals given an anonymous function(key=lambda) and it
will access the element in index 1 (second element since it's considered a interval and
it can be considered a 'coordinate pair')

b. ending_count would be initialized as a floating negative 'infinity' since we 
don't know how long the count is. 

c. Line 12 is going to check to see if the starting and ending points are 
within intervals, if so, then we would want to check to see if the starting
point is greater than or equal to the ending count (line 13). If the if statement
is true, then we would want to increment count by 1 and the ending_point
variable will be assigned to the ending_count. 

d. Once the loop is done, we would want to return the length of the intervals minus the
count. This would provide the minimum intervals that are needed to be removed to ensure
that there are no overlapping intervals.

e. Overall time complexity is O(n log n) because the O(n) is coming from the for loop
where the O(log n) is coming from the intervals.sort because it's sorting through the list
prior to the for loop.
"""