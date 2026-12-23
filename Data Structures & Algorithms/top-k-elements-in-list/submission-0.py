class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        result = []

        for i in range(k):
            most_freq = max(counts, key=counts.get)
            result.append(most_freq)

            del counts[most_freq]

        return result
        


        