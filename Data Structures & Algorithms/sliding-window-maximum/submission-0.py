from collections import deque 

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        window_deque = deque([ ])
        # Head of Q points to idx of largest element within window
        for idx in range(k):
            while window_deque and nums[idx] >= nums[window_deque[-1]]:
                window_deque.pop()
            window_deque.append(idx)
        n = len(nums)
        result = [ ]
        for idx in range(k, n, 1):
            result.append(nums[window_deque[0]])
            jdx = idx - k # index to be popped of window
            if window_deque and jdx == window_deque[0]:
                window_deque.popleft()
            while window_deque and nums[idx] >= nums[window_deque[-1]]:
                window_deque.pop()
            window_deque.append(idx)
        result.append(nums[window_deque[0]])
        return result
            
