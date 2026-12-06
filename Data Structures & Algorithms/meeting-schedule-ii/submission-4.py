"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = []
        ends = []
        
        for i in intervals:
            starts.append(i.start)
            ends.append(i.end)
        
        starts.sort()
        ends.sort()

        max_rooms = 0
        rooms = 0
        s = 0
        e = 0

        while s < len(starts):
            if starts[s] < ends[e]:
                rooms +=1
                max_rooms = max(max_rooms,rooms)
                s+=1
            elif starts[s] >= ends[e]:
                rooms-=1
                e+=1
        
        return max_rooms
        