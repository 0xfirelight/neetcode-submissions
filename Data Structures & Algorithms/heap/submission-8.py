class MinHeap:
    
    def __init__(self):
        self.store = []
        self.size = 0

    def push(self, val: int) -> None:
        self.store.append(val)
        self.heapify_up(self.size)
        self.size += 1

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
        return top
        

    def top(self) -> int:
        return self.store[0] if self.store else -1
        

    def heapify(self, nums: List[int]) -> None:
        self.store = []
        self.size = 0

        for n in nums:
            self.push(n)

        print(self.store)
        

    def heapify_up(self, idx: int) -> None:
        if idx <= 0:
            return 
        
        p_idx = self.parent_idx(idx)

        if self.store[idx] < self.store[p_idx]:
            self.store[idx], self.store[p_idx] = self.store[p_idx], self.store[idx]
            self.heapify_up(p_idx)

    def heapify_down(self, idx: int) -> None:
        if idx >= self.size:
            return

        l_idx = self.left_child_idx(idx)
        # out of bounds
        if l_idx >= self.size:
            return

        val = self.store[idx]
        l_val = self.store[l_idx]
        r_idx = self.right_child_idx(idx)
        # right child out of bounds
        if r_idx >= self.size:
            if val > l_val:
                self.store[l_idx], self.store[idx] = self.store[idx], self.store[l_idx]
            return 

        r_val = self.store[r_idx]

        if r_val >= l_val and val > l_val:
            self.store[l_idx], self.store[idx] = self.store[idx], self.store[l_idx]
            return self.heapify_down(l_idx)
        elif l_val > r_val and val > r_val:
            self.store[r_idx], self.store[idx] = self.store[idx], self.store[r_idx]
            return self.heapify_down(r_idx)

        
    def parent_idx(self, idx: int) -> int:
        return (idx-1) // 2

    def left_child_idx(self, idx: int) -> int:
        return 2 * idx + 1

    def right_child_idx(self, idx: int) -> int:
        return 2 * idx + 2

