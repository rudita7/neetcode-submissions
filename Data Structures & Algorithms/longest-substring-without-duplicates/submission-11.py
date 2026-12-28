class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = [0] * 26
        res = 0
        l = 0
        r = 0
        if not s:
            return 0
        for r, c in enumerate(s):
            index = ord(c) - ord("a")
            while seen and seen[index] >=1:
                length = r - l
                res = max(res, length)
                seen[ord(s[l])-ord("a")] -= 1
                l += 1
                index = ord(c) - ord("a")
            seen[index] += 1
        return res
        

