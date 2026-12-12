class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        l = 0
        r = 0
        total = None

        while total != target:
            r += 1
            if r == len(nums):
                l += 1
                r = l + 1
            total = nums[l] + nums[r]

        
        return [l, r]
        



