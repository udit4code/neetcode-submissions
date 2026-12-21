import heapq as hq

class MedianFinder:

    def __init__(self):
        # Say, incoming item is x
        self.max_heap = [ ] # Max_heap consists of all items in stream so far that are lesser than median
        self.min_heap = [ ] # Min_heap consists of all items in stream so far that are greater than or equal to median

    def addNum(self, num: int) -> None:
        hq.heappush(self.min_heap, num)
        item = hq.heappop(self.min_heap)
        hq.heappush(self.max_heap, -item)

        # Balance heaps: max_heap can have at most same size as min_heap
        if len(self.max_heap) > len(self.min_heap):
            item = hq.heappop(self.max_heap)
            hq.heappush(self.min_heap, -item)

        print(f"max_heap : {self.max_heap}, min_heap : {self.min_heap}")
        

    def findMedian(self) -> float:
        total = len(self.max_heap) + len(self.min_heap)
        if total % 2 == 1:
            return float(self.min_heap[0])
        else:
            return float((self.min_heap[0] + (-self.max_heap[0])) / 2)
        
        