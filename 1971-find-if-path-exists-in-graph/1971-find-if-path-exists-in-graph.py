class Solution(object):
    def validPath(self, n, edges, source, destination):
        from collections import deque
        graph={}
        for i in range(n):
            graph[i]=[]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        queue=deque([source])
        visited={source}
        while queue:
            node=queue.popleft()
            if node==destination:
                return True
            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        return False


        