class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for i in range(len(nums)):
            if nums[i] not in counts:
                counts[nums[i]] = 0
            counts[nums[i]] += 1

        sorted_keys = sorted(counts, key=lambda x: counts[x], reverse=True)
        
        return sorted_keys[:k]
        