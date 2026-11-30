class Node:

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    
    def __init__(self, capacity: int):
        self.size = 0
        self.capacity = capacity
        self.table = [None] * capacity


    def insert(self, key: int, value: int) -> None:
        hkey = self.hash_function(key)
        node = Node(key=key, value=value)

        if not self.table[hkey]:
            self.table[hkey] = node
            self.size += 1
        else:
            prev = None
            current = self.table[hkey]
            while current and current.key != key:
                prev = current
                current = current.next

            if current and current.key == key:
                current.value = value
            else:
                prev.next = node
                self.size += 1
        
        if self.size / self.capacity >= 0.5:
            self.resize()


    def get(self, key: int) -> int:
        hkey = self.hash_function(key) 
        node = self.table[hkey]

        while node and node.key != key:
            node = node.next
        
        return node.value if node else -1

    def remove(self, key: int) -> bool:
        hkey = self.hash_function(key) 

        if not self.table[hkey]:
            return False
        
        prev = None
        curr = self.table[hkey]
        while curr:
            if curr.key == key:
                if prev:
                    prev.next = curr.next
                else:
                    self.table[hkey] = curr.next
                self.size -= 1
                return True
            prev = curr
            curr = curr.next

        return False


    def getSize(self) -> int:
        return self.size


    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        old_table = self.table
        self.capacity = self.capacity * 2
        self.size = 0
        self.table = [None] * self.capacity

        for node in old_table:
            current = node
            while current:
                self.insert(current.key, current.value)
                current = current.next


    def hash_function(self, key) -> int:
        return key % self.capacity

