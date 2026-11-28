class TimeMap:

    def __init__(self):
        self.values = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.values:
            self.values[key].append((timestamp, value))
        else:
            self.values[key] = [(timestamp, value)]
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.values:
            return ""
            
        states = self.values[key]
        res = ""

        l = 0
        r = len(states) - 1

        while l <= r:
            m = (l + r) // 2
            curr = states[m]

            if curr[0] == timestamp:
                return curr[1]
            elif curr[0] < timestamp:
                l = m + 1
                res = curr[1]
            else:
                r = m - 1
        
        return res
