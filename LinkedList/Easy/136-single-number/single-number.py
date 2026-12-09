class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        temp = nums[0]
        prior = nums[0]
        matched = True
        nums.sort()
        print(nums)
        if (len(nums) == 1):
            return nums[0]
        
        for index in range(0, len(nums)): 
            #does this fail for start
            if nums[index] != prior and not(matched):
                return prior
            else:
                matched = False
            if nums[index] == prior and index != 0:
                matched = True

            prior = nums[index] 
        
        return nums[-1]
        