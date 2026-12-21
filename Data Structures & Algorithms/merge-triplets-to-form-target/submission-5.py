class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        def check_if_valid(triplet):
            nonlocal target
            if triplet[0] > target[0] or triplet[1] > target[1] or triplet[2] > target[2]:
                return False
            return True

        filtered_triplets = list(filter(check_if_valid, triplets))
        print(f"filtered_triplets : {filtered_triplets}")
        if len(filtered_triplets) >= 1:
            merge_check_flags = [False] * 3
            for triplet in filtered_triplets:
                if triplet[0] == target[0]:
                    merge_check_flags[0] = True
                if triplet[1] == target[1]:
                    merge_check_flags[1] = True
                if triplet[2] == target[2]:
                    merge_check_flags[2] = True
                all_flags_true = True
                for flag in merge_check_flags:
                    if not flag:
                        all_flags_true = False
                        break
                if all_flags_true:
                    return True
            return False
        return False