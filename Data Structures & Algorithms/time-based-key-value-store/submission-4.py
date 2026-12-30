import bisect
class TimeMap:

    def __init__(self):
        self.map = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = {'times': [], 'values': {}}

        self.map[key]['times'].append(timestamp)
        self.map[key]['values'][timestamp] = value
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map:
            return ""
        arr = self.map[key]['times']
        map = self.map[key]['values']
        ind = bisect.bisect_right(arr, timestamp, 0 , len(arr))

        # print(ind, map, arr)
        if ind == 0: return ""
        return map[arr[ind-1]]
