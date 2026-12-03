class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        digits from 1 to 5: "alph"*(num//1000))
        e.g. "M" * (3749 // 1000) = "MMM"
        """
        roman_numerals = {
            1: "I",
            5: "V",
            10: "X",
            50: "L",
            100: "C",
            500: "D",
            1000: "M"
        }

        div = 1
        output = ""

        # finds the max place of num (e.g. 3749 => 1000)
        while num//(div * 10) != 0:
            div *= 10

        # looping until div place is 0
        while div:
            curr = num // div
            num -= curr * div

            # checks for special cases (e.g. 9 = IX, 4 = IV)
            if curr == 9 or curr == 4:
                output += roman_numerals[div] + roman_numerals[(curr+1)*div]
            else:
                # I don't know how to explain this (e.g. 7 = "V" + "II", 8 = "V" + "III")
                if curr >= 5:
                    output += roman_numerals[5*div]
                    curr -= 5
                if curr < 4:
                    output += roman_numerals[div] * curr
            
            # shifts div place to the right by 1
            div //= 10
        return output
