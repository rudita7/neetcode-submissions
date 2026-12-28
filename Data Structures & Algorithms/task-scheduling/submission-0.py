class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = defaultdict(int)
        for i, task in enumerate(tasks):
            count[task] += 1
        f = max(count.values())
        m = list(count.values()).count(f)
        cycles = f + n * (f-1) + m - 1
        answer = max(int(cycles), int(len(tasks)))
        return answer