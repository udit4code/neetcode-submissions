class Solution:
    def merge(self, intervals: List[List[int]], sort:bool=False) -> List[List[int]]:
        if sort:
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

    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # Given intervals is already sorted by start time
        new_intervals = [ ]
        idx = 0
        new_interval_added = False
        while idx < len(intervals):
            if intervals[idx][0] < newInterval[0]:
                new_intervals.append(intervals[idx])
                idx += 1
            else:
                new_intervals.append(newInterval)
                new_interval_added = True
                break
        if new_interval_added:
            remaining = intervals[idx:]
            new_intervals.extend(remaining)
            print(f"new_intervals so far : {new_intervals}")
            return self.merge(new_intervals)
        else:
            if len(intervals) == 0:
                return [newInterval]
            else:
                # In case, we couldn't adjust newInterval into intervals, then, we have 2 possibilites
                # Case 1 : newInterval has lowest start_time 
                if new_intervals[-1][0] >= newInterval[0]:
                    new_intervals = [newInterval] + new_intervals
                    print(f"new_intervals so far : {new_intervals}")
                    return self.merge(new_intervals)
                # Case 2 : newInterval has highest start_time
                if new_intervals[-1][0] < newInterval[0]:
                    new_intervals.append(newInterval)
                    print(f"new_intervals so far : {new_intervals}")
                    return self.merge(new_intervals)
        return [ ]