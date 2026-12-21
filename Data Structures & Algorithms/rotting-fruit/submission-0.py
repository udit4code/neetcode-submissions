from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        Q = deque([ ])
        m = len(grid)
        n = len(grid[0])
        fresh_fruit_count = 0
        fresh_fruit_coordinates = set([ ])
        for idx in range(m):
            for jdx in range(n):
                if grid[idx][jdx] == 2:
                    Q.append((idx, jdx, 0))
                    grid[idx][jdx] = -1 #  Reuse the grid to mark visited Nodes
                if grid[idx][jdx] == 1:
                    fresh_fruit_count += 1
                    fresh_fruit_coordinates.add((idx, jdx))

        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        time_taken = 0
        while Q:
            curr_x, curr_y, curr_time_taken = Q.popleft()
            # print(f"({curr_x},{curr_y}) with curr_time_taken : {curr_time_taken}")        
            if (curr_x, curr_y) in fresh_fruit_coordinates:
                fresh_fruit_count -= 1
                time_taken = max(time_taken, curr_time_taken)
            for k in range(4):
                next_x = curr_x + dx[k]
                next_y = curr_y + dy[k]
                if 0 <= next_x < m and 0 <= next_y < n:
                    if grid[next_x][next_y] != -1 and grid[next_x][next_y] == 1:
                        grid[next_x][next_y] = -1
                        Q.append((next_x, next_y, curr_time_taken + 1))
        return time_taken if fresh_fruit_count == 0 else -1

