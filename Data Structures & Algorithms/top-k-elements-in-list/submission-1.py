from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        elements = Counter(nums).most_common(k)
        results = []
        for i in elements:
            results.append(i[0])
        return results