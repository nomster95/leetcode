class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        start = startTime.split(":")
        end = endTime.split(":")
        total_start = int(start[0])*60*60 + int(start[1])*60 + int(start[2])
        total_end = int(end[0])*60*60 + int(end[1])*60 + int(end[2])

        return total_end - total_start
        