class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = [0] * 26
        t_count = [0] * 26
        for c in s:
            s_count[ord(c) - 97] += 1
        for c in t:
            t_count[ord(c) - 97] += 1
        return s_count == t_count