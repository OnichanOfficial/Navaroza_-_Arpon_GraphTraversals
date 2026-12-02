class Graph:
    def __init__(self, V):
        self._V = V
        self._adj = []
        for _ in range(V):
            self._adj.append([])

    def addEdge(self, u, v):
        self._adj[u].append(v)
        self._adj[v].append(u)

    def neighbors(self, u):
        return self._adj[u]

    def print_adjacency_list(self):
        for u in range(self._V):
            print(f"Vertex {u}: {self._adj[u]}")

    def bfsFrom(self, start):
        visited = [False] * self._V
        distance = [-1] * self._V
        parent = [-1] * self._V
        queue = []

        visited[start] = True
        distance[start] = 0
        queue.append(start)

        print("BFS Order: ", end="")

        while queue:
            u = queue.pop(0)
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print("\n\nDistance:", distance)
        print("Parent:  ", parent)

if __name__ == "__main__":
    g = Graph(6)

    g.addEdge(0, 1)
    g.addEdge(0, 2)
    g.addEdge(1, 3)
    g.addEdge(2, 4)
    g.addEdge(3, 5)
    g.addEdge(4, 5)

    print("=== Adjacency List ===")
    g.print_adjacency_list()

    print("\n=== BFS from 0 ===")
    g.bfsFrom(0)
    print()