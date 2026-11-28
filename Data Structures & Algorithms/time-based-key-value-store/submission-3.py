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

        for t, v in states:
            if t <= timestamp:
                res = v
            else:
                break
        
        return res
