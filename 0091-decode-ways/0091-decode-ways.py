class Solution(object):
    def numDecodings(self, s):
        """
        :type s: str
        :rtype: int
        """
        if not s or s[0]=="0":
            return 0

        twoBack = 1
        oneBack = 1

        for i in range(1,len(s)):
            curr = 0

            if s[i]!= "0":
                curr += oneBack
            

            val = int(s[i-1 : i+1])
            if 10<=val<=26:
                curr+=twoBack

            twoBack = oneBack
            oneBack = curr
        
        return oneBack