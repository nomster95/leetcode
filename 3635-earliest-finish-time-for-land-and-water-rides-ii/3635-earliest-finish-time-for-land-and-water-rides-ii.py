class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        min_land_time = landStartTime[0] + landDuration[0]
        for i in range(1,len(landDuration)):
            if landStartTime[i]+landDuration[i]<min_land_time:
                min_land_time = landStartTime[i]+landDuration[i]

        rem_water_time = max(min_land_time,waterStartTime[0])+waterDuration[0]
        for i in range(1,len(waterDuration)):
            if max(min_land_time,waterStartTime[i])+waterDuration[i]<rem_water_time:
                rem_water_time = max(min_land_time,waterStartTime[i])+waterDuration[i]

        
        min_water_time = waterStartTime[0] + waterDuration[0]
        for i in range(1,len(waterDuration)):
            if waterStartTime[i]+waterDuration[i]<min_water_time:
                min_water_time = waterStartTime[i]+waterDuration[i]

        rem_land_time = max(min_water_time,landStartTime[0])+landDuration[0]
        
        for i in range(1,len(landDuration)):
            if max(min_water_time,landStartTime[i])+landDuration[i]<rem_land_time:
                rem_land_time = max(min_water_time,landStartTime[i])+landDuration[i]


                

        
        return min(rem_water_time,rem_land_time)    
        





 
        