class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        found_first = False
        
        for digit in "9876543210":
            if digit in s:
                if found_first:
                    return int(digit)
                found_first = True
                
        return -1