'''
input : [12,45,63,20,96,25,10]
output : [12,20,96,10]

Brute-force approach:

arr = list(map(int,input().split()))
res = []
for ele in arr:
    if ele % 2 == 0:
        res.append(ele)
print(res)

arr = list(map(int,input().split()))
i = 0
for j in range(len(arr)):
    if arr[j] % 2 == 0:
        arr[i] = arr[j]
        i += 1
print(arr[:i])

s = input()
li = list(s)
left,right = 0,len(s)-1
while left < right:
    li[left],li[right] = li[right],li[left]
    left += 1
    right -= 1
print("".join(li))
'''

'''
input : [12,45,36,89,75,63,20]
output : [12,36,20]

arr = list(map(int,input().split()))
res = []
for ele in arr:
    if ele % 2 == 0:
        res.append(ele)
print(res)
'''
arr = list(map(int,input().split()))
i = 0
for j in range(len(arr)):
    if arr[j] % 2 == 0:
        arr[i] = arr[j]
        i += 1
print(arr[:i])

'''
Problems:
26. Remove Duplicates from Sorted Array
27. Remove Element
283. Move Zeroes
167. Two Sum II - Input Array Is Sorted
977. Squares of a Sorted Array
'''
from typing import List
def removeDuplicates(nums: List[int]) -> int:
        i = 0
        for j in range(1,len(nums)):
            if nums[i] != nums[j]:
                i += 1
                nums[i] = nums[j]
        return i+1
nums = [0,0,1,1,1,2,2,3,3,4]
print(removeDuplicates(nums))

def removeElement(nums: List[int], val: int) -> int:
    i = 0
    for j in range(len(nums)):
        if nums[j] != val:
            nums[i] = nums[j]
            i += 1
    return i
nums = [3,2,2,3]
val = 3
print(removeElement(nums,val))

def twoSum(numbers: List[int], target: int) -> List[int]:
    left,right = 0,len(numbers)-1
    while left < right:
        s = numbers[left] + numbers[right]
        if s == target:
            return [left+1,right+1]
        elif s > target:
            right -= 1
        else:
            left += 1
            
numbers = [2,7,11,15]
target = 9
print(twoSum(numbers,target))