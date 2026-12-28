class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        res = float("inf")
        output = []
        count = defaultdict(int)
        countS = defaultdict(int)
        for c in count:
            count[c] += 1
        def has_enough():
            for c in t:
                if countS[c] < count[c]:
                    return False
            return True
        l = 0
        for r in range(len(s)):
            if s[r] in count:
                countS[s[r]] += 1
            if has_enough():
                while has_enough():
                    if s[l] in count:
                        countS[s[l]] -= 1
                    l += 1
                length = r-l+2
                if res > length:
                    res = length
                    output.append(s[l-1:r+1])
        if output == []:
            return ""
        return output[-1]


