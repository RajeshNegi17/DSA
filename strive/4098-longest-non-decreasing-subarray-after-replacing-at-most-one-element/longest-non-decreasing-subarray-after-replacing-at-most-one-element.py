class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        prevsublen = 0
        i = 0
        result = 1
        while (i<n):
            j = i
            while (j+1<n and nums[j] <= nums[j+1]):
                j += 1
            currLen = j-i+1

            #Case 1 : len increase by 1 
            result = max(result,min(n,currLen+1))

            #Case 2 : merging case
            if i>=2:
                mergeLeft = nums[i-2] <= nums[i]
                mergeCurr = i+1<n and nums[i-1] <= nums[i+1]

                if (mergeLeft or mergeCurr):
                    result = max(result, prevsublen + currLen)

            prevsublen = currLen
            i = j + 1

        return result