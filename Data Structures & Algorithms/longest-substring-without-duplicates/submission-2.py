class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        res = 0
        streak = 0
        for i in range(len(s)):
            if s[i] in seen:
                streak = 0
                seen.discard(s[i])
                seen.add(s[i])
                streak = 1
            else:
                seen.add(s[i])
                streak += 1
            res = max(streak, res)

        return res




