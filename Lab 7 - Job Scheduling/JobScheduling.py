#Problem 1235 on LeetCode
from bisect import bisect_right


class Solution(object):
    def jobScheduling(self, startTime, endTime, profit):
        jobs = list(zip(startTime, endTime, profit))

        sorted_jobs = sorted(jobs, key=lambda job: job[1])

        predecessor_index = self.predecessor_jobs(sorted_jobs)

        linear_result = self.predecessor_jobs_linear(sorted_jobs)
        binary_result = self.predecessor_jobs(sorted_jobs)
        merge_result = self.predecessor_jobs_merge(sorted_jobs)

        print("Linear: ", linear_result)
        print("Binary: ", binary_result)
        print("Merge: ", merge_result)
        print("All match:", linear_result == binary_result == merge_result)
        
        return self.compute_max_profit(sorted_jobs, predecessor_index)
    #Naive Linear approach: time complexity O(n^2)
    def predecessor_jobs_linear(self, sorted_jobs):
        number_of_jobs = len(sorted_jobs)
        predecessor_index = [-1] * number_of_jobs

        for current_job_index in range (number_of_jobs):
            job_start_time = sorted_jobs[current_job_index][0]
            for previous_job_index in range(current_job_index - 1, -1, -1):
                if sorted_jobs[previous_job_index][1] <= job_start_time:
                    predecessor_index[current_job_index] = previous_job_index
                    break
        return predecessor_index
    #Binary: time complexity O(n log n)
    def predecessor_jobs(self, sorted_jobs):
        finish_times = [job[1] for job in sorted_jobs]
        number_of_jobs = len(sorted_jobs)

        predecessor_index = [-1] * number_of_jobs

        for current_job_index in range (number_of_jobs):
            job_start_time = sorted_jobs[current_job_index][0]
            possible_predecessor = bisect_right(finish_times, job_start_time) - 1

            if possible_predecessor < current_job_index:
                predecessor_index[current_job_index] = possible_predecessor
        return predecessor_index
    
    #Merge-based: time complexity of O(n)
    def predecessor_jobs_merge(self, sorted_jobs):
        number_of_jobs = len(sorted_jobs)
        predecessor_index = [-1] * number_of_jobs

        start_time_order = sorted(range(number_of_jobs), key=lambda i: sorted_jobs[i][0])

        finish_cursor = -1
        start_cursor = 0

        while start_cursor < number_of_jobs:
            current_job = start_time_order[start_cursor]
            job_start_time = sorted_jobs[current_job][0]

            while finish_cursor + 1 < number_of_jobs and sorted_jobs[finish_cursor + 1][1] <= job_start_time:
                finish_cursor += 1
            
            if finish_cursor >= 0 and finish_cursor < current_job:
                predecessor_index[current_job] = finish_cursor
            start_cursor += 1
        return predecessor_index

    def compute_max_profit(self, sorted_jobs, predecessor_index):
        total_jobs = len(sorted_jobs)

        max_profit_at = [0] * (total_jobs + 1)

        for job_position in range(1, total_jobs + 1):
            previous_profit = max_profit_at[job_position - 1]
            current_job_profit = sorted_jobs[job_position - 1][2]
            predecessor_job = predecessor_index[job_position - 1]

            if predecessor_job != -1:
                current_job_profit += max_profit_at[predecessor_job + 1]

            max_profit_at[job_position] = max(previous_profit, current_job_profit)

        return max_profit_at[total_jobs]

"""
a. Line 13 is being used to create a list consisting of a 'zipped' iterator of 
three lists with the names of startTime(integer list), endTime(integer list), 
and profit(also an integer list).

b. line 15 is sorting the jobs list given the element in index 1 and storing
this the values into the sorted_jobs variable. 

c. for the predecessor_index, we will have to use the predecessor_jobs
function and use the sorted jobs list. The self.compute_max_profit would 
then use the sorted jobs and predcessor index in order to find the max profit
without an overlapping time range.

d. the finish times on line 22 would be found if the job number in index 1 is in 
the sorted jobs list. the number of jobs variable would store/find the length of 
the sorted jobs. The predecessor index is being set up as a list of -1s. This
ensure that each -1 is for each job and it means that job has no predecessor yet.

e. line 27-33 would check to see if the current job index is in range of the 
number of jobs. If the current job index is in range, then the variable of 
job_start_time would be used to store the sorted jobs with the current
job index in the first index and an initial value of 0 in the second index. 
The possible predecessor is found by using binary search to find the rightmost
job where the finish time is less than or equal to the current job's start time, 
then subtracting 1 to go back to a zero-based index. 

f. line 31 is going to check to  see if the possible predcessor is less than
the current job index, if this is true, then the predecessor possible_predecessor
is going to be stored into the predecessor_index array

g. line 33 is going to update the entries where the valid predecessor is found. if
the condition is satisfied or not satisfied for any given job, the index is always
going to be returned at the end with whatever values were set and either the predecessor
index is found or -1 if there is not valid predecessor existed for that specific job.

h. In line 36, the total jobs would store the length of sorted jobs. Line 38 is creating
a list of 0s with the length of total jobs + 1 where each index will be storing the maximum
profit achievable up to that job.

i. line 40 would be used to ensure that the job position is in range starting at index 1
and the total jobs + 1. If this is the case then we would wnat to ensure that we are 
keeping the previous profits of the previous job position which is going to be the job_position-1
The current job profit is going to be used to store the sorted jobs at the job position -1 and 
the value at the second index element. The predecessor job is going to be used to find the
predecessor index at the job position - 1. If the predecessor job does not equal a -1, then we
would want to increment the max_profit_at the index of predecessor job + 1 and store it 
in the current job profit. On line 48, we would want to store the max of the previous profits
and the current job profit into the job position index for max proft. Line 50 would then be used to
return the max_profit_at the total jobs. 
"""