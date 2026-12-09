class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:

        left = 0
        mid = 0 
        result = 0
        odd_count = 0

        for right in range(len(nums)):
            if nums[right] %2 != 0:
                odd_count+=1
            
            while odd_count > k :
                if nums[left] %2:
                    odd_count-=1
                left+=1
                mid = left
                
            
            if odd_count == k:
                while nums[mid] %2 == 0:
                    mid+=1

                result += (mid -left) +1 

        return result
            
            


