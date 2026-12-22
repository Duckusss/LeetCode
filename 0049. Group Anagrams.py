class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        hm = {}
        output = []
        p = 0
        for x in strs:
            # simplifies strings (e.g. ate, eat -> aet | nat, tan -> ant)
            # s = ''.join(sorted(x)) # slower
            s = list(x)
            s.sort()
            s = ''.join(s)
            if s not in hm:
                # create a new list of anagrams with a specific index p
                hm[s], p = p, p + 1
                output.append([x])
            else:
                # append x to the list of other anagrams
                output[hm[s]].append(x)
        return output
        
