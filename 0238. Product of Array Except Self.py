class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        input: 1,2,3,4,5
        Π Left (product): 1,1,2,6,24
        Π right (product): 1,5,20,60,120
        answer: left[i] * right[-i]
        
        left = [1]
        right = [1]
        output = []
        for i in range(len(nums)-1):
            left.append(left[i]*nums[i])
            right.append(right[i]*nums[-i-1])
        for i in range(len(nums)):
            output.append(left[i]*right[-i-1])
        return output
        """
        output = [1]
        right = 1
        for i in range(len(nums)-1):
            output.append(output[i]*nums[i])
        for i in range(len(nums)):
            output[-i-1] *= right
            right *= nums[-i-1]
        return output
        
