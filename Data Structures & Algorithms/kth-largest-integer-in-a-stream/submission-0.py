import heapq as hq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.min_heap = [ ]
        self.k = k
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        if self.min_heap:
            hq.heappush(self.min_heap, val)
            if len(self.min_heap) > self.k:
                hq.heappop(self.min_heap)
        else:
            hq.heappush(self.min_heap, val)
        return self.min_heap[0]
