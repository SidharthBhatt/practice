class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        index  = 0 
        size = len(nums)
        while index < size:
            if nums[index] == val:
                nums[index], nums[size-1] = nums[size-1], nums[index]
                size-= 1
            else:
                index+= 1
        return size