from UniqueLinkedList import UniqueLinkedList

class LinearProbingHashTable:
    def __init__(self, MINBUCKETS=2, MINLOADFACTOR=0.1, MAXLOADFACTOR=0.9):
        """Creates a linear probing hash table"""
        if MAXLOADFACTOR >= 1:
            raise ValueError("MAXLOADFACTOR must be less than 1")
        self.MINBUCKETS = MINBUCKETS
        self.MINLOADFACTOR = MINLOADFACTOR
        self.MAXLOADFACTOR = MAXLOADFACTOR

        #initialize hash table with a list of None objects
        self.buckets = [None] * MINBUCKETS
        self.len = 0


    def __len__(self):
        """Returns the number of key,value pairs"""
        return self.len
    
    def __setitem__(self, key, value):
        """Adds or updates (key,value) pair"""
        #finds bucket index
        bucket_index = hash(key) % len(self.buckets)

        while self.buckets[bucket_index] is not None:
            #updates value if key already exists
            if self.buckets[bucket_index][0] == key: #looks at first element in tuple
                self.buckets[bucket_index] = (key, value)
                return
            
            #linear probing: hash collision
            #reassign the bucket the key,value pair is going into
            bucket_index = (bucket_index + 1) % len(self.buckets)

        #if bucket is None
        self.buckets[bucket_index] = key,value
        self.len += 1

        #rehash bucket if needed
        load_factor = self.get_loadfactor()
        if load_factor > self.MAXLOADFACTOR:
            self._rehash(len(self.buckets) * 2)


    def __getitem__(self, key):
        """Returns the value associated with key"""
        #finding bucket index
        bucket_index = hash(key) % len(self.buckets)

        while self.buckets[bucket_index] is not None:
            if self.buckets[bucket_index][0] == key: #looks at first element in tuple
                return self.buckets[bucket_index][1] 
            #looks at new bucket_index if linear probing occurred
            bucket_index = (bucket_index + 1) % len(self.buckets)
        
        raise KeyError(f"{key} not found")

    def __contains__(self, key):
        """Returns True or False"""
        bucket_index = hash(key) % len(self.buckets)

        while self.buckets[bucket_index] is not None:
            #checks to see if the current bucket is a removed pair and if the keys match
            if (self.buckets[bucket_index] != -1) and (self.buckets[bucket_index][0] == key):
                return True
            bucket_index = (bucket_index + 1) % len(self.buckets)

        return False


    def pop(self, key):
        """Removes key:value pair and returns value or raises a KeyError"""
        bucket_index = hash(key) % len(self.buckets)

        while self.buckets[bucket_index] is not None:
            if self.buckets[bucket_index][0] == key:
                #stores value of current key
                value = self.buckets[bucket_index][1]

                #replaces key,value pair with -1
                self.buckets[bucket_index] = -1

                self.len -= 1

                #rehash bucket if needed
                load_factor = self.get_loadfactor()
                if load_factor < self.MINLOADFACTOR:
                    self._rehash(len(self.buckets) // 2)
                
                return value
            bucket_index = (bucket_index + 1) % len(self.buckets)

        raise KeyError(f"{key} not found")


    def get_loadfactor(self):
        """Returns load factor"""
        return self.len/len(self.buckets)
    
    
    def _rehash(self, new_size):
        """Rehashes if the load factor is larger than maximum or smaller than min"""
        new_buckets = [None] * new_size

        for item in self.buckets:
            #Skip if item is None(empty) or -1(removed), rehash if it is a key:value pair
            if item is not None and item != -1:  
                key, value = item
                bucket_index = hash(key) % new_size
                
                #Linear probing
                while new_buckets[bucket_index] is not None:
                    bucket_index = (bucket_index + 1) % new_size  
                new_buckets[bucket_index] = (key, value)

        self.buckets = new_buckets

        
