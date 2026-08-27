#1480. Running Sum of 1d Array
from ast import List


nums = [1,2,3,4]
res = [0] * (len(nums))
for i in range(len(nums)):
    curr_sum = 0
    for j in range(0,i + 1):
        curr_sum += nums[j]
    res[i] = curr_sum
print(res)

#Optimal Solution
nums = [1,2,3,4]
for i in range(1,len(nums)):
    nums[i] = nums[i-1] + nums[i]
print(nums)

#1732. Find the Highest Altitude
class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        n = len(gain)
        alt = [0] * (n+1)
        for i in range(1,n+1):
            alt[i] = alt[i-1] + gain[i-1]
        return max(alt)

#1991. Find the Middle Index in Array
class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        n = len(nums)
        prefix_sum = [0] * (n+1)
        for i in range(1,n+1):
            prefix_sum[i] = prefix_sum[i-1] + nums[i-1]
        for i in range(n):
            if prefix_sum[i] == prefix_sum[n] - prefix_sum[i+1]:
                return i
        return -1

#724. Find Pivot Index
#523. Continuous Subarray Sum