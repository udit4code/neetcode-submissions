class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        '''
            Idea : A[0...n-1] -> A[jdx] is candidate for height of a rectangle.
            For that rectangle, A[left] = height to left of jdx that is just smaller than A[jdx]
            A[right] = height to right of jdx that is just smaller than A[jdx]
            width = (right - 1 - left)
            With stack based simulation, right = idx and left = index_stack.top() - 1
            In stack, we maintain indices such that height grows monotonically
        '''
        n = len(heights)
        index_stack = [ ]
        max_rectangle_area = -1
        for idx in range(n):
            if index_stack:
                # Given heights[idx] is right, what are the possible left values ? All those indices with height lesser than heights[idx]
                while index_stack and heights[index_stack[-1]] > heights[idx]:
                    jdx = index_stack.pop(-1)
                    if index_stack:
                        area = (idx - 1 - index_stack[-1]) * heights[jdx]
                    else:
                        area = (idx - 0) * heights[jdx]
                    if max_rectangle_area < area:
                        max_rectangle_area = area
                index_stack.append(idx)
            else:
                index_stack.append(idx)
        # Now, process the final rectangle whose right is n
        while index_stack:
            jdx = index_stack.pop(-1)
            if index_stack:
                area = (n - 1 - index_stack[-1]) * heights[jdx]
            else:
                area = n * heights[jdx]
            if max_rectangle_area < area:
                max_rectangle_area = area
        return max_rectangle_area
        