class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        prev_interval = None
        merged_intervals = [ ]
        n = len(intervals)
        for idx in range(0, n, 1):
            if idx == 0:
                prev_interval = intervals[0]
            else:
                if prev_interval[1] >= intervals[idx][0]:
                    # if overlap
                    prev_interval[1] = max(intervals[idx][1], prev_interval[1])
                else:
                    # if no overlap
                    merged_intervals.append(prev_interval)
                    prev_interval = intervals[idx]
        merged_intervals.append(prev_interval)
        return merged_intervals