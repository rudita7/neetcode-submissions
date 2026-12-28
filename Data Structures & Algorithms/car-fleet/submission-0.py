class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = defaultdict(int)
        for i in range(len(position)):
            time = (target-position[i])/ speed[i]
            times[time] += 1
        output = len(times)
        return output
            

        