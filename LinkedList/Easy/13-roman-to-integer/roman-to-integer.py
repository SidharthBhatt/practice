class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        sum = 0
        conversion = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000 }
        edge_case = {"IV": 1, "IX": 1, "XL": 10, "XC": 10, "CD": 100, "CM": 100}
        pos = 0
        while pos < len(s): 
            if pos != len(s) - 1 and s[pos:pos+2] in edge_case:
                sum+= conversion[s[pos+1]] - edge_case[s[pos:pos+2]]
                pos += 2
            else:
                sum+= conversion[s[pos]]
                pos += 1

        return sum