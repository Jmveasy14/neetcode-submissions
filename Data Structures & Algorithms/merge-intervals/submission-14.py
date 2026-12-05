class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        intervals.sort(key = lambda i : i[0])
        result = []
        prev = intervals[0]
        for i in range(1,len(intervals)):
            curr = intervals[i]
            #if there is an overlap
            if prev[1] >= curr[0]:
                prev = [prev[0],max(prev[1],curr[1])]
            
            else:
                #non overlap
                result.append(prev)
                prev = curr
        result.append(prev)
        return result
            


        