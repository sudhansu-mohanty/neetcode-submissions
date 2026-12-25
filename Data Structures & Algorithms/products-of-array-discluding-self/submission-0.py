class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        result = []
        length = len(nums)
        for i in range(1, length):
            prefix[i] = prefix[i-1]*nums[i-1]
        for i in range(length-2, -1, -1):
            suffix[i] = suffix[i+1]*nums[i+1]
        for i in range(length):
            result.append(prefix[i]*suffix[i])
        return result