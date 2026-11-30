class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        sign = -1 if x < 0 else 1
        output, num = 0, abs(x)
        maxLim = ((2**31) - 1)//10  # if x(int) is bigger than maxLim, x*10 would exceed the restrictions

        while num:
             # num = num//10  remainder = num%10 
            num, remainder = divmod(num, 10)

            # checks if output would exceed limit before multiplying
            if output > maxLim:
                return 0
            
            output = output*10 + remainder

        output *= sign

        return output
        
