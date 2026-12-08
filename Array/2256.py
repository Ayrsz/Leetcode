import math
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0 
            
        n = len(nums)
        nl = 1
        nr = n-1

        sum_right = sum(nums[1:])
        sum_left = nums[0]
        
        best_diff = abs(math.floor(sum_left/nl) - math.floor(sum_right/nr))
        best_idx = 0
        for i in range(1, n):
            nl, sum_left = nl + 1, sum_left + nums[i]
            nr, sum_right = nr - 1, sum_right - nums[i]
            
            left_avg = math.floor(sum_left/nl)
            
            if nr == 0:
                right_avg = 0
            else:
                right_avg = math.floor(sum_right/nr) 
                
            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_idx = i
            
        return best_idx