class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        visited = set([ ])
        # Use dfs flood-fill to check if possible to navigate from (0, 0) to (m - 1, n - 1)
        def check_if_navigation_possible(curr_x, curr_y, water_level):
            # A/q, we can move from curr_cell to its neighbors ONLY if elevation of both of them is less than or equal to water_level
            nonlocal visited, dx, dy, m, n, grid
            if grid[curr_x][curr_y] > water_level:
                return False
            visited.add((curr_x, curr_y)) # Mark current_cell as visited
            if curr_x == m - 1 and curr_y == n - 1: # Check if we have reached destination
                return True
            for k in range(4):
                next_x = curr_x + dx[k]
                next_y = curr_y + dy[k]
                if 0 <= next_x < m and 0 <= next_y < n: # if legally valid cell
                    if (next_x, next_y) not in visited: # if not visited
                        check_flag = check_if_navigation_possible(next_x, next_y, water_level)
                        if check_flag:
                            return True
            return False # if we can't move to destination via any of its neighbors, then, navigation is not possible
        
        min_water_level = float('inf')
        max_water_level = -float('inf')
        for row_id in range(m):
            for col_id in range(n):
                min_water_level = min(min_water_level, grid[row_id][col_id])
                max_water_level = max(max_water_level, grid[row_id][col_id])

        print(f"min_water_level : {min_water_level}")
        print(f"max_water_level : {max_water_level}")

        low = min_water_level
        high = max_water_level 
        min_time_taken = max_water_level
        while low <= high:
            mid = (low + high)//2
            visited.clear()
            if check_if_navigation_possible(0, 0, mid):
                max_water_level = mid
                high = mid - 1
            else:
                low = mid + 1 
        return max_water_level

