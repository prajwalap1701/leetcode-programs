# Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

# You must write an algorithm that runs in O(n) time and without using the division operation.

 

# Example 1:

# Input: nums = [1,2,3,4]
# Output: [24,12,8,6]
# Example 2:

# Input: nums = [-1,1,0,-3,3]
# Output: [0,0,9,0,0]

class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        result = []

        i = 0
        while i < len(nums):
            temp = 1
            for j in range(len(nums)):
                if i == j:
                    continue
                temp *= nums[j]
            result.append(temp)
            i += 1
        return result


s1 = Solution()

print(s1.productExceptSelf([1,2,3,4]))
print(s1.productExceptSelf([-1,1,0,-3,3]))


# Optimal solution
# def productExceptSelf(self, nums):
#         total_product = 1
#         zero_count = 0
        
#         for num in nums:
#             if num != 0:
#                 total_product *= num
#             else:
#                 zero_count += 1
                
#         result = []
        
#         if zero_count > 1:
#             return [0] * len(nums)
        
#         for num in nums:
#             if num != 0:
#                 if zero_count == 1:
#                     result.append(0)
#                 else:
#                     result.append(total_product // num)
#             else:
#                 result.append(total_product)
        
#         return result