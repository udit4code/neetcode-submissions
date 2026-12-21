class DisjointSetUnion:
    def __init__(self):
        self.parent = { }
        self.size = { }
    
    def add_node(self, u):
        self.parent[u] = u
        self.size[u] = 1

    def is_present(self, u):
        return u in self.parent
    
    def find(self, u):
        if self.parent[u] == u:
            return self.parent[u]
        self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def make_union(self, u, v):
        p_u = self.find(u)
        p_v = self.find(v)
        if p_u != p_v:
            if self.size[p_u] < self.size[p_v]:
                self.parent[p_u] = p_v
                self.size[p_v] += self.size[p_u]
            else:
                self.parent[p_v] = p_u
                self.size[p_u] += self.size[p_v]

    def get_largest_component_size(self):
        component_size = 0
        for u in self.parent:
            p_u = self.find(u)
            component_size = max(component_size, self.size[p_u])
        return component_size

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        return self.longestConsecutive_optimised(nums)

    def longestConsecutive_optimised(self, nums: List[int]) -> int:
        # Time Complexity : O(n)
        max_consecutive_seq_len = 0
        num_set = set(nums) # O(n)
        for num in nums: 
            if (num - 1) not in num_set:
                # If num - 1 is not in set, then, we can start a sequence with num. 
                # Now, start building sequence from num - 1 as long as possible
                seq_len = 1
                while num + seq_len in num_set:
                    seq_len += 1
                max_consecutive_seq_len = max(max_consecutive_seq_len, seq_len)
        return max_consecutive_seq_len

    def longestConsecutive_via_dsu(self, nums: List[int]) -> int:
        # Time Complexity : O(n x Ack), where Ack = Ackerman's function which grows very slowly
        dsu = DisjointSetUnion()
        for num in nums:
            if not dsu.is_present(num):
                dsu.add_node(num)
            if dsu.is_present(num - 1):
                dsu.make_union(num - 1, num)
            if dsu.is_present(num + 1):
                dsu.make_union(num + 1, num)
        return dsu.get_largest_component_size()
        
            