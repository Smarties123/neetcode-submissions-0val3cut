class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        integer_dict = {}

        for i, n in enumerate(nums):
            complement = target - n
            if complement in integer_dict:
                return [integer_dict[complement], i]
            integer_dict[n] = i
        