# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq as hq

class ListNodeWrapper:
    def __init__(self, node: ListNode):
        self.node = node
    
    def __lt__(self, other):
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        min_heap = [ ]
        m = len(lists)
        for list_idx in range(m):
            if lists[list_idx]:
                hq.heappush(min_heap, ListNodeWrapper(lists[list_idx]))
        head = ListNode(-1) # dummy head
        current = head # current ptr

        while min_heap:
            curr_list_wrapper = hq.heappop(min_heap)
            curr_list = curr_list_wrapper.node
            current.next = curr_list
            current = current.next  # Advance current ptr
            
            if curr_list.next:
                hq.heappush(min_heap, ListNodeWrapper(curr_list.next))
        
        return head.next