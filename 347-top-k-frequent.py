from collections import Counter

class Solution:
    def topKFrequent(self, nums, k):
        freq = Counter(nums).most_common(k)
        res = []
        for n, _ in freq:
            res.append(n)
        return res
