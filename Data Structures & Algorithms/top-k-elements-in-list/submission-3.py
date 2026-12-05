class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}
        result = []

        for num in nums:
            #increment count of numbers based on how often we see them, if they arent in freq we initialize it to 1
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] = freq.get(num,0)+1
        #i know this grabs the values not the keys, idk how to sort keys based on values maybe key lambda or something
        stack = sorted(freq.keys(), key = lambda i: freq[i])

#pop from stack k times and add it to result
        for i in range(k):
            result.append(stack.pop())

        return result