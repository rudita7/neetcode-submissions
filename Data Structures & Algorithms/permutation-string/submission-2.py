class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count_s1 = defaultdict(int)
        for c in s1:
            count_s1[c] += 1
        
        l = 0
        counts = defaultdict(int)
        for r in range(len(s2)):
            counts[s2[r]] += 1
            if (r-l)+1 == len(s1):

                if counts == count_s1:
                    return True
                else:
                    while s2[l] in s1 and l < r:
                        counts.clear()
                        l += 1
                        counts[s2[l]] += 1
                    while s2[l] not in s1 and l <= r:
                        counts.pop(s2[l])
                        l += 1
        
        return False
            
        