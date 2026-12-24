class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        result = []

        for _ in range(k):
            most_freq = max(counts, key=lambda x: counts[x])
            result.append(most_freq)

            del counts[most_freq]

        return result
        


        