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