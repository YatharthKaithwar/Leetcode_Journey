class Solution(object):
    def validSquare(self, p1, p2, p3, p4):
        """
        :type p1: List[int]
        :type p2: List[int]
        :type p3: List[int]
        :type p4: List[int]
        :rtype: bool
        """
        points = [p1,p2,p3,p4]
        def distance(a, b):

            return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

        dists = []

        for i in range(4):
            for j in range(i+1,4):
                dists.append(distance(points[i],points[j]))
        dists.sort()
        return (
            dists[0] > 0
            and dists[0] == dists[1] == dists[2] == dists[3]
            and dists[4] == dists[5]
            and dists[4] == 2 * dists[0]
        )
        