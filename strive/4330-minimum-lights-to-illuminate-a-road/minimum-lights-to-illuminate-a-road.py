class Solution:
    def minLights(self, lights: list[int]) -> int:
        count = 0
        cumm = 0
        n = len(lights)
        diff = [0]*n

        for i in range (n):
            if lights[i] > 0:
                v = lights[i]
                left = max(0,i-v)
                right = min(n-1,i+v)

                diff[left] += 1
                if right+1 < n:
                    diff[right+1] -= 1

        for i in range (n):
            cumm += diff[i]
            if cumm == 0:
                cumm +=1
                count += 1
                Range = min(n-1,i+2)
                if Range+1 < n:
                    diff[Range+1] -= 1

        return count




# diff = [0,0,1,-1,0,0,-1,0,]
# cumm = 1