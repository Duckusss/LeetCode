class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        sum([1,2,4,6,8,9,10,12]) - len([1,3,5,7,9])
        sum(even + odd) - len(odd)

        output = 0
        hm = {}
        for letter in s:
            hm[letter] = hm.get(letter,0) + 1
        odd = sum(num & 1 for num in hm.values())
        return sum(hm.values()) - odd + (1 if odd else 0)
        """
        # it solves test cases
        vals = Counter(s).values()
        odd = sum(num & 1 for num in vals)
        return sum(vals) - odd + (1 if odd else 0)
        
