import heapq as hq 

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Time Complexity : O(nlogk)
        priority_queue = [ ] # max_heap of size k
        def get_distance_from_origin(x, y):
            return x**2 + y**2
        for idx, point in enumerate(points):
            if idx == 0:
                distance = get_distance_from_origin(point[0], point[1])
                hq.heappush(priority_queue, (-distance, point))
            else:
                distance = get_distance_from_origin(point[0], point[1])
                hq.heappush(priority_queue, (-distance, point))
                if len(priority_queue) > k:
                    hq.heappop(priority_queue)
        print(priority_queue)
        result = [ ]
        while priority_queue:
            _, point = hq.heappop(priority_queue)
            result.append(point)
        return result

                
        