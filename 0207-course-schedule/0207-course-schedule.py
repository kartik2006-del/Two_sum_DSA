class Solution(object):
    def canFinish(self, numCourse, prerequisites):
        from collections import deque
        complete=0
        queue=deque()
        graph={}
        indegree=[0]*numCourse
        for i in range(numCourse):
            graph[i]=[]
        for u,v in prerequisites:
            graph[v].append(u)
            indegree[u]+=1
        for j in range(len(indegree)):
            if indegree[j]==0:
                queue.append(j)
        while queue:
            node=queue.popleft()
            complete+=1
            for neighbour in graph[node]:
                indegree[neighbour]-=1
                if indegree[neighbour]==0:
                    queue.append(neighbour)
        return numCourse==complete
            