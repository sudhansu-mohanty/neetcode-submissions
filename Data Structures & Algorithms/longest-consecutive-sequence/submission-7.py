class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numset = set(nums)
        longest = 0
        for n in numset:
            if (n-1) not in numset:  # n is a sequence starter
                length = 0
                while (n+length) in numset:
                    length += 1
                longest = max(length, longest)
        return longest