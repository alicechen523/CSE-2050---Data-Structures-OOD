load_factor = self._len / self._num_buckets
        if load_factor >= 2:
            self._rehash(2 * self._num_buckets)