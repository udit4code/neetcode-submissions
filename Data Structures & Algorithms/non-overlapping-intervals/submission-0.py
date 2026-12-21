class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # Step 1 : Sort intervals based on starting time
        sorted_intervals = sorted(intervals, key=lambda interval : (interval[0], interval[1]))
        prev_interval_end_time = -1
        remove_count = 0
        n = len(sorted_intervals)
        for idx in range(n):
            if idx == 0:
                prev_interval_end_time = sorted_intervals[idx][1]
            else:
                if sorted_intervals[idx][0] < prev_interval_end_time: # if there is an overlap
                    remove_count += 1 
                    prev_interval_end_time = min(prev_interval_end_time , sorted_intervals[idx][1])
                else:
                    prev_interval_end_time = sorted_intervals[idx][1]
        return remove_count
        