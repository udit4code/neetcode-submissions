from sortedcontainers import SortedList
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # Step 1 : prepare the adjacency graph
        directed_graph = { }
        for start, end in tickets:
            if start not in directed_graph:
                directed_graph[start] = SortedList( )
            if end not in directed_graph:
                directed_graph[end] = SortedList( ) 
            # Why Sorted Set in Adjacency Graph ? Because we want routes to be lexicographically ordered
            directed_graph[start].add(end)
        print(f"directed_graph : {directed_graph}")
        source = "JFK" # Given in question
        # Step 2 : Now, reconstruct the itinerary : Find Euler Circuit (a circuit starting and ending at same node that travels each edge exactly once)
        itinerary = [ ]
        stack = [ ]
        stack.append(source)
        while stack:
            curr_node = stack[-1] # peek the top node of stack
            if len(directed_graph[curr_node]) > 0: 
                # if there is a neighbor of curr_node to be traversed, traverse it and pop it from neighbors list
                next_node = directed_graph[curr_node][0]
                directed_graph[curr_node].discard(next_node)
                stack.append(next_node)
            else:
                # if there is no neighbor of curr_node to be traversed, then we need to backtrack
                # While backtracking, we need to collect the curr_node and add it to circuit
                stack.pop(-1)
                itinerary.append(curr_node)
        return itinerary[::-1] # reverse it

            
        
        