class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        res = 0
        l = 0
        r = 0
        for r, c in enumerate(s):
            while c in seen:
                seen.remove(s[l])
                l += 1
            length = (r - l)+1
            res = max(res, length)
            seen.add(c)
        if not seen:
            return 0
        return res
        

