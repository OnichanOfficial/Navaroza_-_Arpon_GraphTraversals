class Graph:
    def __init__(self, V):
        self._V = V
        self._adj = []
        for _ in range(V):
            self._adj.append([])

    def addEdge(self, u, v):
        self._adj[u].append(v)
        self._adj[v].append(u)
        # ↑ For a DIRECTED graph: remove only the line above this comment

    def neighbors(self, u):
        return self._adj[u]

    def print_adjacency_list(self):
        for u in range(self._V):
            print(f"Vertex {u}: {self._adj[u]}")

    # Step 1 — DFS from a starting vertex
    def dfsFrom(self, start):
        visited = [False] * self._V
        self._dfs_helper(start, visited)

    # Step 2 — Private recursive helper
    def _dfs_helper(self, u, visited):
        visited[u] = True          # 1. Mark u as visited
        print(u, end=" ")          # 2. Print u immediately
        for v in self.neighbors(u): # 3. Look at each neighbor
            if not visited[v]:     # 4. If not visited, recurse
                self._dfs_helper(v, visited)
        return                     # 5. Return when done

# Step 3 — Main
if __name__ == "__main__":
    g = Graph(6)

    # Build the graph
    g.addEdge(0, 1)
    g.addEdge(0, 2)
    g.addEdge(1, 3)
    g.addEdge(2, 4)
    g.addEdge(3, 5)
    g.addEdge(4, 5)

    # Test A — Print adjacency list
    print("=== Adjacency List ===")
    g.print_adjacency_list()

    # Step 3 — Run DFS
    print("\n=== DFS Traversal from 0 ===")
    g.dfsFrom(0)
    print()