class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
       
        prefix_sum = 0
        suffix_sum = sum(nums)
      
        n = len(nums)
      
        result_index = 0
        min_difference = float('inf')
      
        # Iterate through each element in the array
        for i, num in enumerate(nums):
            
            prefix_sum += num
            suffix_sum -= num
          
            left_average = prefix_sum // (i + 1)
            if n - i - 1 == 0:
                right_average = 0
            else:
                right_average = suffix_sum // (n - i - 1)
          
            # Calculate 
            current_difference = abs(left_average - right_average)
          
            if current_difference < min_difference:
                result_index = i
                min_difference = current_difference
      
        return result_index
