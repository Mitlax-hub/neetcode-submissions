class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        n = len(nums)

       
        for i in range(n - 1):
            if nums[i] == nums[i + 1]:
                nums[i] *= 2
                nums[i + 1] = 0

        w = 0
        for r in range(n):
            if nums[r] != 0:
                nums[w], nums[r] = nums[r], nums[w]
                w += 1

        return nums
        
