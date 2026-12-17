class TimeMap:

    def __init__(self):
        self.mpp = defaultdict(dict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mpp[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        for i in range(timestamp, -1, -1):
            if timestamp in self.mpp[key]:
                return self.mpp[key][timestamp]
            timestamp-=1
        return ""
        
