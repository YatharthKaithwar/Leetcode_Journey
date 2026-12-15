class Solution(object):
    def islandPerimeter(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        row = len(grid)
        col = len(grid[0])
        perimeter = 0

        for r in range(row):
            for c in range(col):
                if grid[r][c]==1:
                    perimeter += 4

                    if r+1<row and grid[r+1][c]==1:
                        perimeter-=2
                    if c+1<col and grid[r][c+1]==1:
                        perimeter-=2
        return perimeter
                    
                
        