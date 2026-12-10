class DynamicArray:
    
    def __init__(self, capacity: int):
        self.store = [None] * capacity
        self.size = 0
        self.capacity = capacity


    def get(self, i: int) -> int:
        return self.store[i]


    def set(self, i: int, n: int) -> None:
        self.store[i] = n


    def pushback(self, n: int) -> None:
        if self.size + 1 > self.capacity:
            self.resize()
        self.store[self.size] = n
        self.size += 1


    def popback(self) -> int:
        el = self.store[self.size-1]
        self.store[self.size-1] = None
        self.size -= 1
        return el
 

    def resize(self) -> None:
        new_capacity = self.capacity * 2
        new_store = [None] * new_capacity

        for i in range(self.capacity):
            new_store[i] = self.store[i]

        self.store = new_store
        self.capacity = new_capacity


    def getSize(self) -> int:
        return self.size
        
    
    def getCapacity(self) -> int:
        return self.capacity
