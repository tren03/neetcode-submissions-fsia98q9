class TimeMap:

    def __init__(self):
        self.m = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.m[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if not self.m[key]:
            return ""
        lower_bound = self.m[key][0][0]
        if timestamp < lower_bound:
            return ""

        arr = self.m[key]
        l = 0
        r = len(arr) - 1

        while l <= r:
            m = (l+r)//2
            t_prev, val = arr[m][0], arr[m][1]

            if t_prev == timestamp:
                return val
            elif timestamp < t_prev:
                r = m - 1
            else:
                ans = self.m[key][m][1]
                l = m + 1
            
        return ans
        
            

        




        
