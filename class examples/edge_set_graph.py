
class EdgeSetGraph:
    def __init__(self, V=(), E=()):
        """Initializes a new graph with vertex set V and edge set E"""
        self._V = set()
        self._E = set()
        for v in V:
            self.addvertex(v)
        for u, v in E:
            self.addedge(u, v)

    def add_vertex(self, v):
        """Add a new vertex v to the graph"""
        self._V.add(v)

    def add_edge(self, u, v):
        """Add a new edge (u,v) to the graph"""
        self._E.add((u, v))

    def remove_edge(self, u, v):
        """Removes the edge (u, v) from the graph"""
        self._E.remove((u,v))

    def __contains__(self, v):
        """Returns true if the vertex v is in the graph, False otherwise"""
        return v in self._V
    
    def has_edge(self, u, v):
        """Return True if the edge (u,v) is in the graph, False otherwise"""
        return (u,v) in self._E
    
    def vertices(self):
        """Returns an iterator over the collection of the vertices"""
        return iter(self._V)
    
    def edges(self):
        """Returns an iterator over the collection of edges"""
        return iter(self._E)
    
    def __len__(self):    
        """Returns the number of vertices in the graph"""
        return len(self._V)

    def neighbors(self, v): #O(|E|) because have to go through all edges
        """Returns an iterator over the out-neighbors of v"""
        for i, j in self._E:
            #all tuples that have v in the first part 
            if i == v:
                yield j #all numbers that share a tuple with v

class AdjacencySetGraph:
    def __init__(self, V=(), E=()):
        """Initializes a new graph with vertex set V and edge set E"""
        self._neighbors = {} #dictionary
        for v in V:
            self.add_vertex(v)
        for u, v in E:
            self.add_edge(u,v)

    def add_vertex(self, v):
        self._neighbors[v] = set()

    def add_edge(self, u, v):
        self._neighbors[u].add(v)

    def remove_edge(self, u, v):
        self._neighbors.remove(v)

    def __contains__(self, v):
        return v in self._neighbors
    
    def has_edge(self, u, v):
        return v in self._neighbors[u]
    
    def vertices(self):
        return iter(self._neighbors)
    
    def edges(self):
        for u in self._neighbors:
            for v in self._neighbors[u]:
                yield (u,v)

    def __len__(self):
        return len(self._neighbors)
    
    def neighbors(self, v):
        return iter(self.neighbors[v])
    
    def is_path(self, seq):
        """Returns True if the vertices in seq form a path in the graph"""
        if len(seq) == 0:
            return False
        
        for i in range(1, len(seq)):
            if not self.has_edge(seq[i-1], seq[i]): #if there is no edge
                return False
            return True
        
        #same thing as above but all in one line
        #return len(seq) > 0 and all(self.has_edge(seq[i-1], seq[i]) for i in range(1, len(seq)))
        #return seq and all(...) -> seq as a boolean to see if it exists

    def is_simple_path(self, seq):
        """Returns True if the path formed is a simple path"""
        #simple path does not repeat any vertices in the path
        pass

    def is_cycle(self, seq):
        """Returns True if the path forms a cycle"""
        #begin and end on the same vertex

    def _connected(self, a, b, visited):
        """Returns True if a is connected to b"""
        if a == b:
            return True
        
        if a in visited:
            return False
        visited.add(a)
        
        for neighbor in self.neighbors(a):
            if self._connected(neighbor, b, visited):
                return True
        return False
    
    def connected(self, a, b, visited):
        """Returns True if a is connected to b"""
        return self._connected(a, b, set())
    
from collections import deque
class UndirectedAdjacencySetGraph(AdjacencySetGraph):
    """edges on both sides"""
    def add_edge(self, u, v):
        AdjacencySetGraph.add_edge(self, u, v)
        AdjacencySetGraph.add_edge(self, v, u)

    def remove_edge(self, u, v):
        AdjacencySetGraph.remove_edge(self, u, v)
        AdjacencySetGraph.remove_edge(self, v, u)

    def edges(self):
        """Returns an iterable collection of the edges"""
        #frozenset are sets that you cannot change after initializing (immutable)
        #can hash bc immutable
        #(u,v) and (v,u) are considered equal and only one of them are in the total set of edges
        E = {frozenset(e) for e in AdjacencySetGraph.edges(self)}
        return iter(E)
    
    def dfs(self, G, v):
        """Returns the set of vertices visited during DFS starting at vertex v"""
        visited = {v} #tree = {v: None}
        self._dfs(G, v, visited) #self._dfs(G, v, tree)
        return visited #return tree
    
    def _dfs(self, G, v, visited):
        for n in G.neighbors(v): 
            if n not in visited: #if n not in tree
                visited.add(n) #tree[n] = v -> neighbor:previous
                self._dfs(G, n, visited) #self._dfs(G, n, tree)

    #this current code uses recursion to keep track of previously visited vertices so that we can backtrack
    #when we reach a vertex that causes a dead end
    #however, we can transform this recursive algorithm into an iterative version by replacing the 
    #function call stack with our own stack class

    def dfs(self, G, v):
        tree = {}
        to_visit = Stack()
        to_visit.push((None, v))

        #while we still have things to visit
        while not to_visit.is_empty():
            prev, curr = to_visit.pop()
            if curr not in tree:
                tree[curr] = prev
                #if curr has neighbors, push on stack
                for n in G.neighbors(curr):
                    to_visit.push((curr, n))

        return tree

    #bfs is when you use another data structure (queue) instead of a stack
    #queue is FIFO
    def bfs(self, G, v):
        tree = {}
        to_visit = Queue()
        to_visit.enqueue((None, v))

        while not to_visit.is_empty():
            prev, curr = to_visit.dequeue()
            if curr not in tree:
                tree[curr] = prev
                for n in G.neighbors(curr):
                    to_visit.enqueue((curr), n)
        
        return tree
    
    def distance(self, G, start, destination):
        """Shortest path problem"""
        tree = self.bfs(self, G, start)
        if destination not in tree:
            return float("inf")
        
        num_edges = 0
        curr_vertex = destination
        while curr_vertex is not start:
            num_edges += 1

            #the number from where curr_vertex came from (prev vertex)
            curr_vertex = tree[curr_vertex] 
            #tracing steps back

        return num_edges


class Entry:
    def __init__(self, item, priority):
        self.item = item
        self.priority = priority
    
class MinHeap:
    def __init__(self):
        self.entries = []

    def __len__(self):
        return len(self.entries)
    
    def add_item(self, item, priority):
        self.entries.append(Entry(item, priority))
        self.upheap(len(self.entries) - 1)
    
    def upheap(self, i):
        L =  self.entries
        parent = (i-1)//2

        #if i is not the root and is smaller than its parent
        if i > 0 and L[i] < L[parent]:
            #swap i and parent
            L[i], L[parent] =  L[parent], L[i]
            self.upheap(parent)

    def remove_min(self):
        L = self.entries
        min = L[0]
        #removing root with two children

        #assign root to the value of last item
        L[0] = L[-1]
        L.pop() #pop off the last item index

        #need to maintain order now 
        self.downheap(0)
        return min
    
    def downheap(self, i):
        L = self.entries
        children = self.children(i)

        if children:
            #gets the min child of the current node
            min_child = min(children, key = lambda x: L[x])

            #swap with current node if min_child is smaller
            if L[i] > L[min_child]:
                L[i], L[min_child] = L[min_child], L[i]
                self.downheap(min_child)

    def _left(self, i):
        return 2*i+1
    def _right(self, i):
        return 2*i+2

    def children(self, i):
        left = self._left(i)
        right = self._right(i)

        children = []
        #checks if left and right are within the indices of the heap
        #appends children to list if they are within the bounds
        if left < len(self.entries):
            children.append(left)
        if right < len(self.entries):
            children.append(right)
        return children

class Maze:
    def solve_maze(self, M):
        """Takes a NxN square matrix maze and returns a 
        solution starting at position (0,0) and ending at 
        position (N-1, N-1)"""

        start = (0,0)
        N = len(M)
        end = (N-1, N-1)

        dfs_tree = maze_dfs



from collections import deque
class Graph:
    def __init__(self, V=(), E=()):
        self.neighbors = {}
        for v in V:
            self.add_vertex(v)
        for e in E:
            self.add_edge(e)

    def add_vertex(self, v):
        self.neighbors[v] = set()

    def add_edge(self, e):
        u,v = e
        self.neighbors[u] = v

    def vertices(self):
        return iter(self.neighbors)
    
    def _neighbors(self, v):
        return iter(self.neighbors[v])
    
    def fewest_edges(self, v):
        """Fewest edges -> bfs
        Returns a dictionary of vertex:min_distance from vertex v"""
        tree = {}
        to_visit = deque()
        to_visit.append((None, v))
        shortest_paths = {u:float("inf") for u in self.vertices()}
        shortest_paths[v] = 0

        while to_visit:
            prev, curr = to_visit.popleft()
            if curr not in tree:
                tree[curr] = prev
                shortest_paths[curr] = shortest_paths[prev] + 1

                for n in self.neighbors:
                    to_visit.append((curr, n))

        return shortest_paths

    def bfs(self, v):
        tree = {}
        to_visit = deque()
        to_visit.append((None, v))

        while to_visit:
            prev, curr = to_visit.popleft()
            if curr not in tree:
                tree[curr] = prev
                for n in self.neighbors:
                    to_visit.append((curr), n)

        return tree
    
    def dfs(self, v):
        pass