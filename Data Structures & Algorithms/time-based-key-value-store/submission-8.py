class TimeMap:

    def __init__(self):
        self.time = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        l = 0
        r = len(self.time[key])-1
        pos = []
        while l <=r:
            values = self.time[key]
            if l == r:
                pos.append(values[l])
            mid = (l+r)//2
            if values[mid][0] == timestamp:
                return values[mid][1]
            elif values[mid][0] > timestamp: 
                r = mid -1
            else:
                l = mid + 1 
        if pos:
            if pos[0][0] < timestamp:
                return pos[0][1]
        else:
            return ""
