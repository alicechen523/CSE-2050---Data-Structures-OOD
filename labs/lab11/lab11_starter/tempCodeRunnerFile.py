if v not in self._neighbors:
            raise KeyError(f"Vertex {v} not in graph")
        del self._neighbors[v]