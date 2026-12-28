class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = []
        res = 0
        l = 0
        r = 0
        if not s:
            return 0
        for r, c in enumerate(s):
            while c in seen:
                length = r - l
                res = max(res, length)
                seen.pop(0)
                l += 1
            seen.append(c)
        return res
        

