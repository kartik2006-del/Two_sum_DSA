class Solution(object):
    from collections import deque
    def validPath(self, n, edges, source, destination):
        queue=deque([source])
        visited={source}
        graph={}
        for i in range(n):
            graph[i]=[]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        while queue:
            node=queue.popleft()
            if node==destination:
                return True
            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        return False

        