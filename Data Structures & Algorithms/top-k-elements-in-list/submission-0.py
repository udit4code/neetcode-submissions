import heapq as hq

class Solution:
    def topKFrequent_via_heap(self, nums: List[int], k: int) -> List[int]:
        # Time Complexity : O(nlogk)
        top_k = [ ]
        freq_map = { }
        for num in nums:
            if num not in freq_map.keys():
                freq_map[num] = 1
            else:
                freq_map[num] += 1
        priority_queue = [ ]
        for num, freq in freq_map.items():
            hq.heappush(priority_queue, (freq, num))
            if len(priority_queue) > k:
                hq.heappop(priority_queue)
        while priority_queue:
            freq, num = hq.heappop(priority_queue)
            top_k.append(num)
        return top_k

    def topKFrequent_via_bucketsort(self, nums: List[int], k: int) -> List[int]:
        top_k = [ ]
        freq_map = { } # freq[x] = y => frequency of item x is y
        max_freq = -1
        for num in nums:
            if num not in freq_map.keys():
                freq_map[num] = 1
            else:
                freq_map[num] += 1
            max_freq = max(max_freq, freq_map[num])

        rev_freq_map = [None] * (max_freq + 1) # rev_freq_map[x] = [y1, y2] => Means, y1, y2 have frequency x
        for num, freq in freq_map.items():
            if not rev_freq_map[freq]:
                rev_freq_map[freq] = [ ]
            rev_freq_map[freq].append(num)
        for freq in range(max_freq, -1, -1):
            if rev_freq_map[freq]:
                for num in rev_freq_map[freq]:
                    top_k.append(num)
                    if len(top_k) == k:
                        return top_k
        return top_k
        
        


    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        return self.topKFrequent_via_bucketsort(nums, k)
        

        