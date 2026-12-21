import heapq as hq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-stone for stone in stones]
        hq.heapify(max_heap)
        while len(max_heap) > 1:
            x = (-1) * hq.heappop(max_heap)
            y = (-1) * hq.heappop(max_heap)
            if x != y:
                if x > y:
                    x = x - y
                    hq.heappush(max_heap, -x)
                else:
                    y = y - x
                    hq.heappush(max_heap, -y)
        return (-1) * max_heap[0] if len(max_heap) == 1 else 0
        