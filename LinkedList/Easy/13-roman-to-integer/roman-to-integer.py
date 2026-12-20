class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        total = 0
        conversion = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000 }
        edge_case = {"IV", "IX", "XL", "XC", "CD", "CM"}
        pos = 0
        while pos < len(s): 
            if s[pos:pos+2] in edge_case:
                total+= conversion[s[pos+1]] - conversion[s[pos]] 
                pos += 2
            else:
                total+= conversion[s[pos]]
                pos += 1

        return total