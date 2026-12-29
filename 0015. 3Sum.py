class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]

        Sol 1: O(n^3 * noSol)
        i = 0
        output = []
        while i < len(nums):
            j = i + 1
            while j < len(nums):
                k = j + 1
                while k < len(nums):
                    if nums[i] + nums[j] + nums[k] == 0:
                        output.append([nums[i], nums[j], nums[k]])
                    k += 1
                j += 1
            i += 1
        i = 0
        output2 = []
        # [3,-2,-1], [-2,-1,3]
        # if min([3,-2,-1]) == min([3,-2,-1]) and max([3,-2,-1]) == max([3,-2,-1]) 
        # then the two lists are duplicates
        for a in output:
            dup = False
            for b in output2:
                if min(a) == min(b) and max(a) == max(b):
                    dup = True
                    break
            if not dup:
                output2.append(a)
        return output2

        Sol 2 (better implementation of dupe check, still slow): O(n^3)
        # sort to simplify duplicate check
        nums.sort()
        triples = set()

        n = len(nums)

        # loops through each triplet
        for i in range(n):
            for j in range(i+1, n):
                for k in range(j+1, n):
                    # add each valid triplet to 'triples'
                    if nums[i] + nums[j] + nums[k] == 0:
                        triples.add((nums[i], nums[j], nums[k]))
        # returns the list of valid triplets
        return list(triples)
        """
        # Sol 3: O(n^2)
        # sort to simplify duplicate check
        nums.sort()
        triples = set()

        i, n = 0, len(nums)
        while i < n:
            left, right = i+1, n-1
            target = -nums[i]
            while left < right:
                if nums[left] + nums[right] < target:
                    left += 1
                elif nums[left] + nums[right] > target:
                    right -= 1
                else:
                    triples.add((nums[i], nums[left], nums[right]))
                    left += 1
                    right -= 1
            while i + 1 < n and nums[i] == nums[i+1]:
                i += 1
            i += 1

        # returns the list of valid triplets
        return list(triples)
