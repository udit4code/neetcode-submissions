class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Time Complexity : O(n)
        # The duplicate will be the number at which we enter the cycle
        # Step 1 : Check if cycle detected. 
        # If no cycle detected due to intersection of 2 pointers, then, it means there are no duplicates.
        slow = nums[0]
        fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        #  Step 2 : As cycle is detected, now, we need to find the entrance to the cycle
        # Now, to find the entrance, it is okay to go by 1 step each for both fast and slow ptr
        fast = slow
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow