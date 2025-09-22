class Graph_ES:
    def __init__(self, V=(), E=()):
        """Initializes with optional sets of vertices V and edges E"""
        self._V = set()
        self._E = set()
        for v in V:
            self.add_vertex(v)
        for e in E:
            self.add_edge(e)

    def __len__(self):
        """Returns the number of vertices in the graph"""
        return len(self._V)
    
    def __iter__(self):
        return iter(self._V)
    
    def add_vertex(self, v):
        """Adds vertex v to graph"""
        self._V.add(v)

    def remove_vertex(self, v):
        """Removes vertex v from graph, raises KeyError if v is not in graph"""
        if v not in self._V:
            raise KeyError(f"Vertex {v} not in graph")
        self._V.remove(v)

    def add_edge(self, e):
        """Adds edge e from graph"""
        self._E.add(e)

    def remove_edge(self, e):
        """Removes edge e from graph, raises KeyError if e is not in graph"""
        if e not in self._E:
            raise KeyError(f"Edge {e} not in graph")
        self._E.remove(e)

    def _neighbors(self, v):
        """Returns an iterable collection of neighbors of vertex v"""
        #O(e) 
        for i, j in self._E:
            #all edges that have v in first part
            if i == v:
                yield j #yield the pair corresponding with v


class Graph_AS:
    def __init__(self, V=(), E=()):
        """Initializes with optional sets of vertices V and edges E"""
        self.neighbors = {} #dictionary
        for v in V:
            self.add_vertex(v)
        for e in E:
            self.add_edge(e)

    def __len__(self):
        """Returns the number of vertices in the graph"""
        return len(self.neighbors)
    
    def __iter__(self):
        """Iterates over all vertices in graph"""
        return iter(self.neighbors)
    
    def add_vertex(self, v):
        """Adds vertex v to graph"""
        #adds key v with value empty set to dictionary
        self.neighbors[v] = set()

    def remove_vertex(self, v):
        """Removes vertex v from graph, raises KeyError if v is not in graph"""
        if v not in self.neighbors:
            raise KeyError(f"Vertex {v} not in graph")
        del self.neighbors[v]

    def add_edge(self, e):
        """Adds edge e from graph"""
        u,v = e
        self.neighbors[u].add(v)

    def remove_edge(self, e):
        """Removes edge e from graph, raises KeyError if e is not in graph"""
        u,v = e
        if u not in self.neighbors or v not in self.neighbors[u]:
            raise KeyError(f"Edge {e} not in graph")
        self.neighbors[u].remove(v)
        
    def _neighbors(self, v):
        """Returns an iterable collection of neighbors of vertex v"""
        #O(1), returns all the numbers contained in the set
        return iter(self.neighbors[v])
    
