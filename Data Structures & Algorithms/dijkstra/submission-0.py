
import heapq

class Solution:
    def shortestPath(self, n, edges, src):

        graph = [[] for _ in range(n)]

        # Build adjacency list
        for u, v, weight in edges:
            graph[u].append((v, weight))
            graph[v].append((u, weight))

        def Dijkstra(n, graph, src):

            dis = [float('inf')] * n
            dis[src] = 0

            pq = [(0, src)]

            while pq:

                d, u = heapq.heappop(pq)

                # Ignore outdated distances
                if d > dis[u]:
                    continue

                for v, weight in graph[u]:

                    new_dis = d + weight

                    if new_dis < dis[v]:

                        dis[v] = new_dis

                        heapq.heappush(pq, (new_dis, v))

            return {i: dis[i] for i in range(n)}

        return Dijkstra(n, graph, src)
