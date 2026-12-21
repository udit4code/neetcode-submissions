class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        if numCourses:
            directed_graph = {u : [ ] for u in range(numCourses)}
            indegree = [0] * numCourses
            outdegree = [0] * numCourses
            for u, v in prerequisites:
                # v is prerequisite of u
                directed_graph[v].append(u)
                indegree[u] += 1
                outdegree[v] += 1
            # Apply Kahn's Topological Sorting Algorithm
            Q = deque([ ])
            for u in range(numCourses):
                if indegree[u] == 0:
                    Q.append(u)
            if Q:
                # Proceed ahead if at least 1 node with indegree 0 is found, else return False
                completed_courses = [ ]
                while Q:
                    curr_node = Q.popleft()
                    completed_courses.append(curr_node)
                    for next_node in directed_graph[curr_node]:
                        if next_node not in completed_courses:
                            indegree[next_node] -= 1
                            if indegree[next_node] == 0:
                                Q.append(next_node)
                # Check if all the courses are covered
                if len(completed_courses) == numCourses:
                    return completed_courses
            return [ ]
        return [ ]