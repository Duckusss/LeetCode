class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int

        test case:
        Input: s = "abcdcba"
        Output: 4
        """
        # Ls => Last seen
        LS = {}
        # Left index of the current string
        L = 0
        maxLen = 0
        for i in range(len(s)):
            # finds if s[i] is present in the hashmap
            if LS.get(s[i]) is None:
                # creates a new key
                LS[s[i]] = i
            else:
                # Only updates L to skip the duplicate 
                # if the previous duplicate's index is bigger than L
                L = max(L, LS[s[i]] + 1)

                # Updates the key val to the new index (same as creating a new key)
                LS[s[i]] = i
            
            # Keeps the largest length substring
            maxLen = max(maxLen, i - L + 1)
        return maxLen
