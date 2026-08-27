#1493. Longest Subarray of 1's After Deleting One Element
from ast import List
def longestSubarray(self, nums: List[int]) -> int:
    left,max_len = 0,0
    zeros = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        while zeros > 1:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        max_len = max(max_len,right-left+1)
    return max_len-1

#1004. Max Consecutive Ones III
def longestOnes(self, nums: List[int], k: int) -> int:
    left,max_len = 0,0
    zeros = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        max_len = max(max_len,right-left+1)
    return max_len

#930. Binary Subarrays With Sum
