import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}
        result = []
        heap = []

        for num in nums:
            #increment count of numbers based on how often we see them, if they arent in freq we initialize it to 1
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] = freq.get(num,0)+1

        
        for num, count in freq.items():
            heapq.heappush(heap,(count,num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        result = [num for count,num in heap]

        return result
        