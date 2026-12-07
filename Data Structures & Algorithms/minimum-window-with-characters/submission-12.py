class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        countS = defaultdict(int)
        countT = defaultdict(int)
        for c in t:
            countT[c] += 1
        output = []
        l = 0
        for r in range(len(s)):
            countS[s[r]] += 1
            for key in countT:
                valid = True
                if countT[key] > countS[key]:
                    valid = False
                    break
            if valid:
                while countS[s[l]] > countT[s[l]] and l < r:
                    countS[s[l]] -= 1
                    l += 1
                output.append((r-l+1, s[l:r+1]))
        
        if output == []:
            return ""
        output = sorted(output)
        return output[0][1]

