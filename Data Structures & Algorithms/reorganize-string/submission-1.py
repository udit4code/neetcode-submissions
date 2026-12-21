import heapq as hq
class Solution:
    def reorganizeString(self, s: str) -> str:
        max_freq = 0
        freq_map = { }
        for ch in s:
            if ch not in freq_map:
                freq_map[ch] = 1
            else:
                freq_map[ch] += 1
            max_freq = max(max_freq, freq_map[ch])
    
        if max_freq > len(s)//2 +1:
            return ""

        max_heap = [ ]
        for ch, freq in freq_map.items():
            hq.heappush(max_heap, (-freq, ch))
        builder = [ ]
        while max_heap:
            if len(builder) == 0:
                freq, ch = hq.heappop(max_heap)
                builder.append(ch)
                freq = (-1) * freq
                freq = freq - 1
                if freq > 0:
                    hq.heappush(max_heap, (-freq, ch))
            else:
                # Find the first item on max_heap which is not same as the last ch pushed into builder
                # For this, we pop out all ch from max_heap which are same as the last ch pushed into builder and place them temporarily in rejected.
                rejected = [ ]
                while max_heap and max_heap[0][1] == builder[-1]:
                    item = hq.heappop(max_heap)
                    rejected.append(item)
                if len(max_heap) == 0:
                    # if we have exhausted max_heap and we are yet to find one such ch, then, it means, we can't proceed ahead
                    return ""
                else:
                    # After popping out as much as possible, if max_heap is still not empty, then, it means, we are at the cusp of finding a candidate.
                    freq, ch = hq.heappop(max_heap)
                    builder.append(ch)
                    freq = (-1) * freq
                    freq = freq - 1
                    if freq > 0:
                        hq.heappush(max_heap, (-freq, ch)) 
                # For the next iteration, again push the rejected items back to max_heap
                if len(rejected) > 0:
                    for item in rejected:
                        hq.heappush(max_heap, item)
                
        if len(builder) == len(s):
            return "".join(builder)
        return ""