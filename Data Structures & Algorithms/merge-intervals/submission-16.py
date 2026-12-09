class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort(key = lambda i: i[0])

        prev = intervals[0]
        result = []

        for i in range(1,len(intervals)):
            curr = intervals[i]

            if prev[1] >= curr[0]:
                prev = [prev[0],max(prev[1],curr[1])]
            
            elif prev[1] < curr[0]:
                result.append(prev)
                prev = curr

        result.append(prev)
        return result
            


        