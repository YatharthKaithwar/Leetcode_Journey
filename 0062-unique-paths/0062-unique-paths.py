class Solution(object):
    def uniquePaths(self, m, n):
        """
        :type m: int
        :type n: int
        :rtype: int
        """
        t = [[0]*n for _ in range(m)]

        t[0][0]=1

        for r in range(1,m):
            t[r][0]= 1

        for c in range(1,n):
            t[0][c] = 1

        for i in range(1,m):
            for j in range(1,n):
                t[i][j]=t[i-1][j] + t[i][j-1]
        
        return t[m-1][n-1]
