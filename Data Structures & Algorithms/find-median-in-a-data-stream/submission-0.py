class MedianFinder:
    def __init__(self):
        self.small = []
        self.large = []
    def addNum(self, num: int) -> None:
        if not self.small:
            heapq.heappush(self.small, -num)
        elif self.small and num <= -self.small[0]:
            heapq.heappush(self.small, -num)
        elif self.small and num > -self.small[0]:
            heapq.heappush(self.large, num)
        if len(self.small) > 1 + len(self.large):
            val = heapq.heappop(self.small)
            heapq.heappush(self.large, -val)
        elif len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)
    def findMedian(self) -> float:
        if (len(self.small) + len(self.large)) % 2:
            return float(-self.small[0])
        else:
            return float((-self.small[0] + self.large[0])/2)
        