class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        from collections import deque
        queue=deque()
        completed=0
        graph={}
        indegree=[0]*numCourses
        for i in range(numCourses):
            graph[i]=[]
        for u,v in prerequisites:
            graph[v].append(u)
            indegree[u]+=1
        for j in range(len(indegree)):
            if indegree[j]==0:
                queue.append(j)
        while queue:
            node=queue.popleft()
            completed+=1
            for neighbour in graph[node]:
                indegree[neighbour]-=1
                if indegree[neighbour]==0:
                    queue.append(neighbour)
        return completed==numCourses

