class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        visited = {0}
        stack = [0]

        while stack:
            curr_room = stack.pop()
            for key in rooms[curr_room]:
                if key not in visited:
                    visited.add(key)
                    stack.append(key)
        return len(visited)==len(rooms)            