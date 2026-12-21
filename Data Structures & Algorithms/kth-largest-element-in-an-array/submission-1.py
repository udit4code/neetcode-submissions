import heapq as hq
class Solution:
    def findKthLargest_via_priority_queue(self, nums: List[int], k: int) -> int:
        min_heap = [ ] # We maintain a min_heap of k elements
        for num in nums:
            if min_heap:
                if len(min_heap) < k:
                    hq.heappush(min_heap, num)
                else:
                    hq.heappush(min_heap, num)
                    hq.heappop(min_heap)
            else:
                hq.heappush(min_heap, num)
        # print(f"min_heap = {min_heap}")
        kth_largest = min_heap[0]
        return kth_largest

    def findKthLargest(self, nums: List[int], k: int) -> int:
        return self.findKthLargest_via_priority_queue(nums, k)