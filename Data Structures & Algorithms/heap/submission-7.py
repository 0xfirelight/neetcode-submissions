
class MinHeap:
    
    def __init__(self):
        self.store = []
        self.size = 0

    def push(self, val: int) -> None:
        self.size += 1
        self.store.append(val)
        self.heapify_up(self.size-1)

    def pop(self) -> int:
        if self.size == 0:
            return -1

        self.size -= 1
        if self.size == 0:
            return self.store.pop()

        top = self.store[0]
        bottom = self.store.pop()

        self.store[0] = bottom
        self.heapify_down(0)

        print(top)
        return top


    def top(self) -> int:
        if self.size == 0:
            return -1

        return self.store[0]
        
    def heapify(self, nums: List[int]) -> None:
        self.store = []
        self.size = 0

        for n in nums:
            self.push(n)

    def heapify_up(self, i: int):
        p_idx = self.parent(i)

        while i >= 0 and p_idx >= 0 and self.store[i] < self.store[p_idx]:
            self.store[i], self.store[p_idx] = self.store[p_idx], self.store[i]
            i = p_idx
            p_idx = self.parent(i)

    def parent(self, i: int) -> int:
        return (i - 1) // 2
    
    def left_child(self, i: int) -> int:
        return 2 * i + 1

    def right_child(self, i: int) -> int:
        return 2 * i + 2

    def heapify_down(self, i: idx):
        if i >= self.size:
            return

        lIdx = self.left_child(i)
        if lIdx >= self.size:
            return

        rIdx = self.right_child(i)
        lValue = self.store[lIdx]

        v = self.store[i]
        if rIdx >= self.size:
            if v > lValue: 
                self.store[lIdx], self.store[i] = self.store[i], self.store[lIdx]
            return

        rValue = self.store[rIdx]

        if lValue > rValue and v > rValue:
            self.store[rIdx], self.store[i] = self.store[i], self.store[rIdx]
            self.heapify_down(rIdx)
        elif rValue > lValue and v > lValue: 
            self.store[lIdx], self.store[i] = self.store[i], self.store[lIdx]
            self.heapify_down(lIdx)
        elif v > lValue:
            # case where rValue == lValue
            self.store[lIdx], self.store[i] = self.store[i], self.store[lIdx]
            self.heapify_down(lIdx)




            

        
        
        