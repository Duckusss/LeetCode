class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str

        Solution 1(Time limit exceeded):
        maxLen = 1
        maxStr = s[0]
        
        # makes center always odd (e.g. a-b-a, b-b)
        s = "-".join(s)

        # Moves center along s
        for c in range(len(s)-1):
            # range left/right
            r = 1

            # keeps the palindrome in the boundaries of 0:len(s)
            while c >= r and c + r < len(s):
                # stops if left is not a mirror of right
                if s[c-r:c] != s[c+r:c:-1]:
                    break
                
                # new palindrome
                new = s[c-r:c+1+r].replace("-","")

                # keeps the longest palindrome
                if len(new) > maxLen:
                    maxStr = new
                    maxLen = len(new)

                # print(maxStr, new)

                r += 1
        return maxStr
        """
        # Solution 2(pass):
        if not s:
            return ""
 
        start, max_len = 0, 1
 
        for i in range(len(s)):
            # Odd-length palindromes (single character center)
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                current_len = right - left + 1
                if current_len > max_len:
                    start = left
                    max_len = current_len
                left -= 1
                right += 1
            
            # Even-length palindromes (gap between two characters)
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                current_len = right - left + 1
                if current_len > max_len:
                    start = left
                    max_len = current_len
                left -= 1
                right += 1
 
        return s[start : start + max_len]
