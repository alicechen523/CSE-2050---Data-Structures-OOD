class EvenList:
    def __init__ (self, collection):
        self.collection = collection
        #self._collection = [i for i in collection if i % 2 == 0]

        for num in collection:
            if num % 2 != 0:
                self.collection.remove(num)
    
    def add(self, int):
        if int % 2 == 0:
            self.collection.append(int)
        #self._collection.append(int)

    def remove(self, int):
        self.collection.remove(int)
    
    def numbers(self):
        return sorted(self.collection, reverse = True)
    

if __name__ == '__main__':
    list = EvenList([4, 5, 6, 7, 8])
    print(list.numbers())