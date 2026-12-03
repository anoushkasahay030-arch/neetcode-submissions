class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq

        freq = {}
        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1 

        min_heap = list()
        for key, value in freq.items():
            if len(min_heap) < k:
                heapq.heappush(min_heap, (value, key))
            else:
                heapq.heappushpop(min_heap, (value, key))

        ans = list()
        for value, key in min_heap:
            ans.append(key)
        
        return ans
        