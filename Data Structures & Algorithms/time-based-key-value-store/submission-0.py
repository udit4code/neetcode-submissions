class TimeMap:

    def __init__(self):
        self.datastore = { }

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.datastore.keys():
            self.datastore[key] = [ ]
        self.datastore[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key in self.datastore.keys():
            # Apply Binary Search on This List based on TimeStamp to find floor of TimeStamp
            left = 0
            right = len(self.datastore[key]) - 1
            candidate_idx = -1
            while left <= right:
                mid = left + (right - left)//2
                if self.datastore[key][mid][0] == timestamp:
                    return self.datastore[key][mid][1]
                else:
                    if timestamp < self.datastore[key][mid][0]:
                        right = mid - 1
                    else:
                        candidate_idx = mid
                        left = mid + 1
            if candidate_idx != -1:
                return self.datastore[key][candidate_idx][1]
        return ""
