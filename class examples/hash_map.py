class Record:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __repr__(self):
        return f"{self.key}: {self.value}"
    
    def __hash__(self):
        return hash(self.key)
    
class HashMap:
    def __init__(self):
        self._num_buckets = 8
        #empty lists for each index of buckets
        self._buckets = [[] for i in range(self._num_buckets)]
        self._len = 0

    def __len__(self):
        return self._len
    
    def __setitem__(self, k, v):
        #find which bucket in which to put the k:v pair
        bucket_index = hash(k) % self._num_buckets
        #points to which empty list index
        bucket = self._buckets[bucket_index]
    
        #check if key is in the bucket
        for record in bucket:
            #if the record in the bucket has key k
            if record.key == k:
                record.value = v
                return
            
        #if record does not have matching key, create a new record in that bucket
        bucket.append(Record(k,v))
        #incremement length
        self._len += 1

        #check load fator and see if we need to rehash
        load_factor = self._len / self._num_buckets
        if load_factor >= 2:
            self._rehash(2 * self._num_buckets)

    def __getitem__(self, k):
        #find which bucket should ontain the k:v pair
        bucket = self.__buckets(k)
        
        #check for record with matching key
        for record in bucket:
            if record.key == k:
                return record.value
        
        #if key not found, raise KeyError
        raise KeyError("k not in bucket")
    
    def __contains__(self, k):
        #find which bucket should ontain the k:v pair
        bucket = self.__buckets(k)

        #check for record with matching key
        for record in bucket:
            if record.key == k:
                return True
        return False
    
    def remove(self, k):
        #find which bucket should ontain the k:v pair
        bucket = self.__buckets(k)

        #find record with matching key
        record_to_delete = None
        for record in bucket:
            if record.key == k:
                record_to_delete = record

        if record_to_delete is None:
            raise KeyError("k not in bucket; cannot delete")

        bucket.remove(record_to_delete)
        self._len -= 1

    def __buckets(self, k):
        """refractored code"""
        bucket_index = hash(k) % self._num_buckets
        bucket = self._buckets[bucket_index]
        return bucket
    
    def _rehash(self, bucket_size):
        #new bucket list
        new_buckets = [[] for i in range(bucket_size)]

        #reinsert all records into new bucket list
        for bucket in self._buckets:
            for record in bucket:
                new_bucket_index = hash(record) % bucket_size
                new_buckets[new_bucket_index].append(record)

        #assign member variables
        self._buckets = new_buckets
        self._num_buckets = bucket_size
    
    
    
