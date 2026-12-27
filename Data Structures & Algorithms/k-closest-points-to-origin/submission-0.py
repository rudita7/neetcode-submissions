import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        output = []
        for i, [x,y] in enumerate(points):
            points[i] = (math.sqrt((x)**2 + (y)**2), [x,y])
        heapq.heapify(points)
        for _ in range(k):
            distance, point = heapq.heappop(points)
            output.append(point)
        return output