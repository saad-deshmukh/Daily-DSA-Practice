'''Given an integer array nums and an integer k, modify the array in the following way:
choose an index i and replace nums[i] with -nums[i].
You should apply this process exactly k times. You may choose the same index i multiple times.
Return the largest possible sum of the array after modifying it in this way.
Example 1:
Input: nums = [4,2,3], k = 1
Output: 5
Explanation: Choose index 1 and nums becomes [4,-2,3].'''

class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        nums.sort()
        i = 0 
        while i < len(nums) and k > 0:
            if nums[i] < 0:
                nums[i] = -nums[i]
                k -= 1
                i += 1
            else:
                break
        if k % 2 == 1:
            nums.sort()
            nums[0] = -nums[0]
        return sum(nums)
obj  = Solution()
print(obj.largestSumAfterKNegations([4,2,3],1))