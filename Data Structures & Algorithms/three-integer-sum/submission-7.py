class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        triplets = []   
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]: continue
            left = i +1 
            right = len(nums)-1
            while left < right:
                curr_sum = nums[left] + nums[right]
                if curr_sum == -nums[i]:
                    triplet = [nums[left], nums[right], nums[i]]
                    print(triplet)
                    triplets.append(triplet)
                    left += 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif curr_sum < -nums[i]:
                    left += 1
                else:
                    right -= 1
        return(triplets)
                