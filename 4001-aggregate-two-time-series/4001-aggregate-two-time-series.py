class Solution:
    def aggregateTimeSeries(self, series1: list[list[int]], series2: list[list[int]]) -> list[list[int]]:
        i,j = 0,0
        ans = []
        while i!=len(series1) and j!=len(series2):
            if series1[i][0]<series2[j][0]:
                ans.append([series1[i][0],series1[i][1]+series2[j][1]])
                i+=1
            elif series1[i][0]>series2[j][0]:
                ans.append([series2[j][0],series1[i][1]+series2[j][1]])
                j+=1
            else:
                ans.append([series1[i][0],series1[i][1]+series2[j][1]])
                i+=1
                j+=1

        if i==len(series1) and j==len(series2):
            return ans
        elif i==len(series1):
            while j!=len(series2):
                ans.append([series2[j][0],series2[j][1]]) 
                j+=1
        else:
            while i!=len(series1):
                ans.append([series1[i][0],series1[i][1]])
                i+=1

        return ans                           



        