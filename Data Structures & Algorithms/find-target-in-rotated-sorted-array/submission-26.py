class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #nums=[3,4,5,6,1,2] target = 1
        left = 0
        right = len(nums) -1

        while left <= right:
            #check if the sides are sorted
            #left side
            mid = (left+right) //2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid -1
                else:
                    left = mid + 1
            
            elif nums[mid] <= nums[right]:
                if nums[mid] < target <= nums[right]:
                    left = mid +1
                else:
                    right = mid -1
        
        return -1
        