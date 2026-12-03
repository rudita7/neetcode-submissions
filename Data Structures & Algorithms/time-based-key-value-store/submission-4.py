class TimeMap:

    def __init__(self):
        self.count = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.count[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        l = 0
        r = len(self.count[key])-1
        pos = len(self.count[key])-1
        while l <= r:
            value = self.count[key]
            mid = (l+r)//2
            if value[mid][1] == timestamp:
                return value[mid][0]
            elif value[mid][1] <= timestamp:
                l = mid + 1
            else:
                r = mid -1
        if r >=0:
            return value[r][0]
        else:
            return ""

