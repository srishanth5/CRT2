# 930. Binary Subarrays With Sum
from typing import List


class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        def at_most(k: int) -> int:
            if k < 0:
                return 0
            left = 0
            res = 0
            curr = 0
            for right, val in enumerate(nums):
                curr += val
                while curr > k:
                    curr -= nums[left]
                    left += 1
                res += right - left + 1
            return res

        return at_most(goal) - at_most(goal - 1)

nums = [0,0,0,0,0]
goal = 0
print(Solution().numSubarraysWithSum(nums, goal)) 

#1248. Count Number of Nice Subarrays
class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        def sub_arr(target):
            if target < 0:
                return 0
            left,count,odd = 0,0,0
            for right in range(len(nums)):
                if nums[right] % 2 == 1:
                    odd += 1
                while odd > target:
                    if nums[left] % 2 == 1:
                        odd -= 1
                    left += 1
                count += (right - left + 1)
            return count
        return sub_arr(k) - sub_arr(k-1)