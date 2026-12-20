class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # your code, indented one more level
        seen = set()
        for x in nums:
            if x in seen:
                return True
            else:
                seen.add(x)
        return False