class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter = {}
        for x in nums:
            counter[x] = counter.get(x, 0)+1  # remember this pls
        buckets = [[] for _ in range(len(nums)+1)]
        for num, freq in counter.items():
            buckets[freq].append(num)

        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for item in buckets[freq]:
                result.append(item)

        return result[:k]