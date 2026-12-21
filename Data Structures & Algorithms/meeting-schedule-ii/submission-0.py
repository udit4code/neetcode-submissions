"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # Idea : Min No of days to schedule all meetings without conflict = Max number of active meetings at a given point of time 
        # We will use line-sweeping algorithm
        # Prepare an events array, where each item is an event of 2 types : "start" or "end"
        events = [ ]
        for interval in intervals:
            events.append((interval.start, "start"))
            events.append((interval.end, "end"))
        # Sort the events array based on timestamp and in case of tie, prioritise "start" event ahead of "end" event
        sorted_events = sorted(events, key=lambda item : (item[0], item[1]))
        max_active_meetings = 0
        active_count = 0
        m = len(sorted_events)

        for event_idx in range(m):
            if sorted_events[event_idx][1] == "start":
                # Case 1 : in case event is of "start", then increment active_count -> It means we have entered into some active meeting
                active_count += 1
                max_active_meetings = max(max_active_meetings, active_count)
            elif sorted_events[event_idx][1] == "end":
                 # Case 1 : in case event is of "end", then decrement active_count -> It means we have exited an active meeting
                active_count -= 1
            else:
                pass 
        return max_active_meetings