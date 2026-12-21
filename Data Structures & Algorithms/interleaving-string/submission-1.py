class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) == len(s3):
            def check_util(idx, jdx, kdx):
                # idx for s1, jdx for s2, kdx for s3
                nonlocal s1, s2, s3
                if idx >= len(s1):
                    print(f"s1 is exhausted, checking s2 : {s2[jdx:]} vs s3 : {s3[kdx:]}")
                    while jdx < len(s2) and kdx < len(s3):
                        if s2[jdx] == s3[kdx]:
                            kdx += 1
                            jdx += 1
                        else:
                            return False
                    return True
                if jdx >= len(s2):
                    print(f"s2 is exhausted, checking s1 : {s1[idx:]} vs s3 : {s3[kdx:]}")
                    while idx < len(s1) and kdx < len(s3):
                        if s1[idx] == s3[kdx]:
                            kdx += 1
                            idx += 1
                        else:
                            return False
                    return True
                if s1[idx] == s3[kdx]:
                    print(f"Matched s1[{idx}] = {s1[idx]} with s3[{kdx}] = {s3[kdx]}")
                    check_by_forwarding_s1 = check_util(idx + 1, jdx, kdx + 1)
                    if check_by_forwarding_s1:
                        return True
                if s2[jdx] == s3[kdx]:
                    print(f"Matched s2[{jdx}] = {s2[jdx]} with s3[{kdx}] = {s3[kdx]}")
                    check_by_forwarding_s2 = check_util(idx, jdx + 1, kdx + 1)
                    if check_by_forwarding_s2:
                        return True
                return False
            return check_util(0, 0, 0)
        return False