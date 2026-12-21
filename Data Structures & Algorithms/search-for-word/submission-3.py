class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # Time Complexity : O((m x n) x 4^k ) where k = len(word)
        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        m = len(board)
        n = len(board[0])
        visited = set([ ])

        def search_util(word_idx, row_id, col_id):
            nonlocal word, board, dx, dy, m, n, visited
            if word_idx < len(word):
                if board[row_id][col_id] == word[word_idx]:
                    visited.add((row_id, col_id))
                    # print(f"word_idx : {word_idx} , row_id : {row_id} , col_id : {col_id} with visited {visited}")
                    is_neighbor_traversed = False # True if it is possible to traverse to any one of its 4 neighbors
                    for k in range(4):
                        next_row_id = row_id + dx[k]
                        next_col_id = col_id + dy[k]
                        if 0 <= next_row_id < m and 0 <= next_col_id < n:
                            if (next_row_id, next_col_id) not in visited:
                                check = search_util(word_idx + 1, next_row_id, next_col_id)
                                if not is_neighbor_traversed:
                                    is_neighbor_traversed = True 
                                if check:
                                    return True
                    if not is_neighbor_traversed:
                        # Special case : Say Grid is 1x1 "a" and our word is "a"
                        # In this case, we can't go beyond to any neighbor. So, we have to somehow prepone the check instead of checking in the next function call
                        if word_idx + 1 == len(word):
                            return True
                    visited.remove((row_id, col_id))
                else:
                    # print(f"word_idx : {word_idx} , row_id : {row_id} , col_id : {col_id} with visited {visited}")
                    return False
            else:
                # print(f"word_idx : {word_idx} , row_id : {row_id} , col_id : {col_id} with visited {visited}")
                return True # Means we have exhausted the word

        for row_id in range(m):
            for col_id in range(n):
                if search_util(0, row_id, col_id):
                    return True
        return False
        