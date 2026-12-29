class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int

        nums.sort()
        n = len(nums)
        output = nums[0] + nums[1] + nums[2]
        for i in range(n-2):
            for j in range(i+1, n-1):
                for k in range(j+1, n):
                    S = nums[i]+nums[j]+nums[k]
                    if abs(S - target) < abs(output - target):
                        output = S
        return output
        """
        # [-4,-2,1,2], -3

        nums.sort()
        output = nums[0] + nums[1] + nums[2]
        dist = abs(output - target)
        i, n = 0, len(nums)
        while i < n:
            if 3 * nums[i] > target + dist:
                break
            left, right = i+1, n-1
            T = target - nums[i]
            while left < right:
                S = nums[left] + nums[right]
                if abs(S - T) < dist:
                    output = S + nums[i]
                    dist = abs(output - target)
                if S < T:
                    left += 1
                elif S > T:
                    right -= 1
                else:
                    return S + nums[i]
            while i + 1 < n and nums[i] == nums[i+1]:
                i += 1
            i += 1
        return output
