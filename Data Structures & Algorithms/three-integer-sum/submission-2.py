class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        
        seen = set()
        result = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            left = i+1
            right = len(nums) - 1
            while left < right:
                sum_nums = nums[i] + nums[left] + nums[right]
                if sum_nums == 0:
                    triplet = tuple(sorted((nums[i],nums[left],nums[right])))
                    if triplet not in seen:
                        seen.add(triplet)
                        result.append(list(triplet))
                    left+=1
                    right-=1
                elif sum_nums > 0:
                    right -=1
                
                elif sum_nums < 0:
                    left+=1

        return result
    

        