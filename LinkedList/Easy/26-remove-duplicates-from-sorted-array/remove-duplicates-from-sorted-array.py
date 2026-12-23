class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = 1
        prev = nums[0]
        index = 1
        while index < len(nums):
            # what would index++ do here
            if nums[index] == prev:
                nums.pop(index)
                index-= 1

            else:
                prev = nums[index]
                total+= 1
            index+= 1
            
        return total
    
        