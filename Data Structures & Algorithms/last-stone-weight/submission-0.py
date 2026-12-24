class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i, stone in enumerate(stones):
            stones[i] = -stone
        heapq.heapify(stones)
        while len(stones) > 1:
            y = -heapq.heappop(stones)
            x = -heapq.heappop(stones)
            if y -x != 0:
                diff = y-x
                heapq.heappush(stones, -diff)
        if stones:
            return -stones[0]
        else:
            return 0