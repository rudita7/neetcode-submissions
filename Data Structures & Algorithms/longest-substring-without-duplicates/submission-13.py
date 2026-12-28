class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        res = 0
        l = 0
        r = 0
        if not s:
            return 0
        for r, c in enumerate(s):
            length = r - l
            res = max(res, length)
            while c in seen:
                seen.remove(s[l])
                l += 1
            seen.add(c)
        return res
        

