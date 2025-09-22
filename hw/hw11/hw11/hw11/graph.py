# This file left intentionally blank.
from queue import Queue
from stack import Stack

class Graph:
    def __init__(self, V=(), E=()):
        raise NotImplementedError
    
    def connected(self, v1, v2):
        """Returns True (False) if there is (is not) a path from v1 to v2"""
        return self._connected(v1, v2, set())
    
    def _connected(self, v1, v2, visited):
        """Returns True (False) if there is (is not) a path from v1 to v2"""
        if v1 == v2:
            return True
        
        if v1 in visited:
            return False
        visited.add(v1)

        for neighbor in self.neighbors(v1):
            if self._connected(neighbor, v2, visited):
                return True
        return False

    def bfs(self, v):
        """Returns a valid bfs tree (dictionary)"""
        tree = {}
        to_visit = Queue()
        #add to stack
        to_visit.enqueue((None, v))

        while to_visit:
            prev, curr = to_visit.dequeue()
            if curr not in tree:
                tree[curr] = prev
                for n in self.neighbors(curr):
                    to_visit.enqueue((curr, n))
        return tree

    def dfs(self, v):
        """Returns a valid dfs tree (dictionary)"""
        tree = {}
        to_visit = Stack()
        to_visit.push((None, v))

        while to_visit:
            prev, curr = to_visit.pop()
            if curr not in tree:
                tree[curr] = prev
                for n in self.neighbors(curr):
                    to_visit.push((curr, n))
        return tree

    def shortest_path(self, v1, v2):
        """Returns tuple of the min distance between v1 and v2 
        and a list containing the edges of the min distance path """
        tree = self.bfs(v1)
        if v2 not in tree:
            return (float("inf"), None)
        
        num_edges = 0
        curr_vertex = v2
        edge_list = []
        while curr_vertex is not v1:
            num_edges += 1

            if tree[curr_vertex] is not None:
                #the number from where curr_vertex came from (prev vertex)
                edge_list.append((tree[curr_vertex], curr_vertex))
            curr_vertex = tree[curr_vertex] 
            #tracing steps back

        edge_list.reverse()
        return (num_edges, edge_list)

    
        """Returns a tuple of True and a list of edges that comprise a cycle if the graph has a cycle"""
    #     visited = set()
    #     stack = []
    #     for v in self:
    #         if v not in visited:
    #             if self._has_cycle_helper(v, visited, stack):
    #                 return True, stack
    #     return False, None

    # def _has_cycle_helper(self, v, visited, stack):
    #     visited.add(v)
    #     stack.append(v)
    #     for neighbor in self.neighbors(v):
    #         if neighbor not in visited:
    #             if self._has_cycle_helper(neighbor, visited, stack):
    #                 return True
    #         elif neighbor in stack:
    #             stack.append(neighbor)
    #             return True
    #     stack.pop()
    #     return False
    def has_cycle(self):
        visited = set()
        cycle_path = []

        for v in self:
            if v not in visited:
                if self._has_cycle_dfs(v, visited, None, cycle_path):
                    return True, cycle_path[::-1]  # Reverse the path to match the expected output

        return False, None

    def _has_cycle_dfs(self, v, visited, parent, cycle_path):
        visited.add(v)
        for neighbor in self.neighbors(v):
            if neighbor not in visited:
                if self._has_cycle_dfs(neighbor, visited, v, cycle_path):
                    return True
            elif parent is not None and parent != neighbor:
                cycle_path.append((v, neighbor))
                return True
        return False

class AdjacencySetGraph(Graph):
    def __init__(self, V = (), E = ()):
        self._neighbors = {} #dict 
        for v in V:
            self.add_vertex(v)
        for u, v in E:
            self.add_edge(u,v)

    def __iter__(self):
        """Returns an iterator over all vertices in the graph"""
        return iter(self._neighbors)
    
    def add_vertex(self, v):
        """Adds a vertex to the graph"""
        self._neighbors[v] = set()

    def add_edge(self, u, v):
        """Adds an edge to the graph"""
        self._neighbors[u].add(v)

    def neighbors(self, v):
        """Returns an iterator of all of the neighbots of vertex v"""
        return iter(self._neighbors[v])
    
class EdgeSetGraph(Graph):
    def __init__(self, V=(), E=()):
        self.V = set()
        self.E = set()
        for v in V:
            self.add_vertex(v)
        for u, v in E:
            self.add_edge(u, v)

    def __iter__(self):
        """Return an iterator over all vertices in the graph"""
        return iter(self.V)

    def add_vertex(self, v):
        """Adds vertex to graph"""
        self.V.add(v)

    def add_edge(self, u, v):
        """Adds edge to graph"""
        self.E.add((u,v))

    def neighbors(self, v):
        for i, j in self.E:
            if i == v:
                yield j




    

#2) balanced BST -> O(logn)
#7) replace with largest node from left subtree or smallest node from right subtree
#