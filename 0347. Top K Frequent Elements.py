class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """

        def get_value(item):
            return hm[item]
        
        hm = {}
        
        # creates hashmap of num frequency
        for x in nums:
            hm[x] = hm.get(x,0)+1
        
        # sorts tuples by value and returns the keys
        return sorted(hm.keys(), key=get_value, reverse = True)[:k]
        
