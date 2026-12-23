class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        counter_swapped = [[value, key] for key, value in counter.items()]
        counter_swapped.sort(reverse=True)
        result = []
        for i in range(k):
            result.append(counter_swapped[i][1])
        return result
