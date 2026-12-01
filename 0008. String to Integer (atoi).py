class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        digits = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        maxLim = (2**31) - 1
        minLim = -(2**31)
        sign = 1
        output = 0
        i = 0

        # Return 0 if string is empty
        if not s:
            return 0
        
        # Ignores leading whitespaces
        while i < len(s) and s[i] == " ":
            i += 1
        
        # If index is out of range, return 0
        if i == len(s):
            return 0
        
        # Identifies sign
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1
        
        # Append numbers up until the next non-digit index
        while i < len(s) and s[i] in digits:
            output = output * 10 + int(s[i])
            if output * sign >= maxLim:
                return maxLim
            if output * sign <= minLim:
                return minLim
            i += 1

        # Apply sign and return
        output *= sign
        
        return output
