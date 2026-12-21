"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = sorted(intervals, key=lambda interval: (interval.start, interval.end))
        n = len(intervals)
        for idx in range(1, n, 1):
            if intervals[idx].start < intervals[idx - 1].end: # if overlap, then we cannot accommodate !
                return False
        return True