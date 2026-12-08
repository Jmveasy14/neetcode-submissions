from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adj = defaultdict(list)
        visited_courses = set()
        for course,prereq in prerequisites:
            adj[prereq].append(course)
        state = [0] * numCourses
        def dfs(c):
            if state[c] == 1:
                return False
            
            elif state[c] == 2:
                return True
            
            state[c] = 1
            for nxt in adj[c]:
                if not dfs(nxt):
                    return False

            state[c] = 2
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False

        return True
