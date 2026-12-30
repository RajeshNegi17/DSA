class Solution:
    def minLights(self, lights: list[int]) -> int:
        count = 0
        n = len(lights)
        diff = [0]*n
        curr_sum = 0
        for i,value in enumerate(lights):
            if value > 0:
                start =  max(0, i - value)
                end = min(n-1,i+value)

                diff[start] += 1
                if end+1 <n :
                    diff[end+1] -= 1
        for i in range (len(diff)):
            curr_sum += diff[i]
            if curr_sum==0:
                count+=1
                curr_sum += 1 
                Range = min(n-1,i+2)
                if Range+1 <n :
                    diff[Range+1] -= 1
        return count

#diff= [0,0,1,-1,0,0,-1,0,0]
#curr = 0,1,2,1,1,1,0