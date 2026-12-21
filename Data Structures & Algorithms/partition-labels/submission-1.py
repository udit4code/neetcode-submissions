class Solution:
    def merge(self, intervals):
        prev_interval = None
        merged_intervals = [ ]
        n = len(intervals)
        for idx in range(n):
            if idx == 0:
                prev_interval = intervals[idx]
            else:
                if prev_interval[1] >= intervals[idx][0]: 
                    # if there is an overlap
                    prev_interval[1] = max(prev_interval[1], intervals[idx][1])
                else: 
                    # if there is no overlap
                    merged_intervals.append(prev_interval)
                    prev_interval = intervals[idx]
        merged_intervals.append(prev_interval)
        return merged_intervals

    def partitionLabels(self, s: str) -> List[int]:
        # From python 3.7.x, insertion order is maintained in python
        # Step 1 : Populate ch_to_interval_map and extract intervals in sorted fashion
        ch_to_interval_map = { }
        for idx, ch in enumerate(s):
            if ch not in ch_to_interval_map:
                ch_to_interval_map[ch] = [idx, idx]
            else:
                ch_to_interval_map[ch][1] = idx
        partition_lens = [ ]
        # print(f"ch_to_interval_map : {ch_to_interval_map}")
        intervals = list(ch_to_interval_map.values())
        # Step 2 : merge the intervals
        merged_intervals = self.merge(intervals)
        # print(f"merged_intervals : {merged_intervals}")
        # Step 3 : map each interval's length
        partition_lens = list(map(lambda interval : interval[1] - interval[0] + 1, merged_intervals))
        return partition_lens

        