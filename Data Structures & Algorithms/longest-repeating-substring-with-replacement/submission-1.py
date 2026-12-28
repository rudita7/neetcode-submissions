class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        counts = defaultdict(int)
        for i in range(len(s)):
            for j in range(i, len(s)):
                counts[s[j]] += 1
                replacement = (j-i)+1 - max(counts.values())
                if replacement > k:
                    counts.clear()
                    j -= 1
                    break
            
            res = max(res, ((j-i)+1))
        
        return res
