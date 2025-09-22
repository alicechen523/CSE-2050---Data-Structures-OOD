from UniqueLinkedList import UniqueLinkedList

class SeparateChainingHashTable:
    def __init__(self, MINBUCKETS=2, MINLOADFACTOR=0.5, MAXLOADFACTOR=1.5):
        """Creates a separate chaining hash table"""
        self.MINBUCKETS = MINBUCKETS
        self.MINLOADFACTOR = MINLOADFACTOR
        self.MAXLOADFACTOR = MAXLOADFACTOR
        #initialize with a list of MINBUCKETS UniqueLinkedLists
        self.buckets = [UniqueLinkedList() for i in range(MINBUCKETS)]
        self.len = 0

    def __len__(self):
        """Returns the number of key,value pairs"""
        return self.len
    
    def __setitem__(self, key, value):
        """Adds or updates (key,value) pair"""
        #finding the bucket index 
        bucket_index = hash(key) % len(self.buckets)
        bucket = self.buckets[bucket_index]

        if key in bucket: #if key is already in bucket, update value
            bucket[key] = value
        else:
            bucket.add(key, value)
            self.len += 1

            #rehash bucket if needed
            load_factor = self.get_loadfactor()
            if load_factor > self.MAXLOADFACTOR:
                self._rehash(len(self.buckets) * 2)


    def __getitem__(self, key):
        """Returns value associated with key or raises a KeyError"""
        #finding the bucket index 
        bucket_index = hash(key) % len(self.buckets)
        bucket = self.buckets[bucket_index]

        try:
            return bucket.get(key)
        except KeyError:
            raise KeyError(f"{key} not found")

    def __contains__(self, key):
        """Returns True or False"""
        #finding the bucket index 
        bucket_index = hash(key) % len(self.buckets)
        bucket = self.buckets[bucket_index]

        return key in bucket


    def pop(self, key):
        """Removes key:value pair and returns value or raises a KeyError"""
        #finding the bucket index 
        bucket_index = hash(key) % len(self.buckets)
        bucket = self.buckets[bucket_index]

        try:
            value = bucket.get(key)
            bucket.remove(key)
            self.len -= 1

            #rehash bucket if needed
            load_factor = self.get_loadfactor()
            if load_factor < self.MINLOADFACTOR:
                self._rehash(len(self.buckets) // 2)

            return value
        
        except KeyError:
            raise KeyError(f"{key} not found")
        
    
    def get_loadfactor(self):
        """Returns the current load factor"""
        return self.len/len(self.buckets)
    
    
    def _rehash(self, new_buckets):
        """Rehashes if the load factor is larger than maximum or smaller than min"""
        new_L = [UniqueLinkedList() for i in range(new_buckets)]

        for bucket in self.buckets:
            for key, value in bucket:
                new_bucket_index = hash(key) % new_buckets
                bucket = new_L[new_bucket_index]
                bucket.add(key, value)
        self.buckets = new_L

    
    
            

    