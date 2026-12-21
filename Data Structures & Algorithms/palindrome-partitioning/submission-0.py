class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # Time Complexity : O(n^2) + O(2^n)
        is_palindrome = {}
        n = len(s)
        # Step 1 : Preprocess to get is_palindrome for fast-lookups
        for substring_len in range(1, n + 1, 1):
            for start in range(0, n - substring_len + 1, 1):
                end = start + substring_len - 1
                if start == end:
                    is_palindrome[(start, end)] = True
                elif start + 1 == end:
                    is_palindrome[(start, end)] = (s[start] == s[end])
                else:
                    if s[start] == s[end]:
                        is_palindrome[(start, end)] = is_palindrome[(start + 1, end - 1)]
                    else:
                        is_palindrome[(start, end)] = False
        partitions = [ ]
        # Step 2 : Collect partitions via backtracking
        def collect_partitions(idx, partition_so_far):
            nonlocal is_palindrome
            if idx >= len(s):
                partitions.append([substring for substring in partition_so_far])
                return
            for jdx in range(idx, n, 1):
                if is_palindrome[(idx, jdx)]:
                    partition_so_far.append(s[idx : jdx + 1])
                    collect_partitions(jdx + 1, partition_so_far)
                    partition_so_far.pop(-1) # backtracking
        collect_partitions(0, [ ])
        return partitions
        