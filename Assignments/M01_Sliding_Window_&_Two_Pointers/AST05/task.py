from typing import List

def productExceptSelf(nums: List[int]) -> List[int]:
    n = len(nums)
    res = [1] * n
    
    # Count zeros and calculate product of non-zero elements
    zero_count = nums.count(0)
    
    if zero_count > 1:
        # If more than one zero, all products are 0
        return [0] * n
    
    if zero_count == 1:
        # If exactly one zero, only that position gets the product of non-zero elements
        non_zero_product = 1
        zero_index = -1
        for i in range(n):
            if nums[i] == 0:
                zero_index = i
            else:
                non_zero_product *= nums[i]
        res = [0] * n
        res[zero_index] = non_zero_product
        return res
    
    # No zeros - use prefix-suffix approach
    left_product = 1
    for i in range(n):
        res[i] = left_product
        left_product *= nums[i]

    right_product = 1
    for i in range(n - 1, -1, -1):
        res[i] *= right_product
        right_product *= nums[i]

    return res


if __name__ == '__main__':
    arr = list(map(int, input().split()))
    print(productExceptSelf(arr))