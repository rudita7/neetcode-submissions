class TimeMap:

    def __init__(self):
        self.time = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        l = 0
        r = len(self.time[key])-1
        pos = float('-inf')
        while l <=r:
            values = self.time[key]
            mid = (l+r)//2
            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] > timestamp: 
                r = mid -1
            else:
                if pos < values[mid][0]:
                    pos = values[mid][1]
                l = mid + 1 
        if pos != float('-inf'):
           return pos
        else:
            return ""
