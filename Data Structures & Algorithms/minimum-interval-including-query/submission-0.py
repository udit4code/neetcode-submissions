import heapq as hq

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # Sort all the intervals via start-time and then, by end-time in case of tie
        sorted_intervals = sorted(intervals, key=lambda item: (item[0], item[1]))
        print(f"sorted_intervals : {sorted_intervals}")
        m = len(queries)
        result = [-1] * m
        for idx, key in enumerate(queries):
            # for query key, find all intervals whose start_time < key and add them to a min_heap
            min_heap = [ ]
            for start, end in sorted_intervals:
                if start <= key:
                    # In min_heap, we store (interval_len, start, end) as we want the smallest interval that can accommodate key
                    min_heap.append((end - start + 1, start, end))
                else:
                    break
            hq.heapify(min_heap)
            # Now, pop from min_heap until the topmost element can accommodate key
            while min_heap and min_heap[0][-1] < key:
                hq.heappop(min_heap)
            if min_heap:
                result[idx] = min_heap[0][0]
        return result
        