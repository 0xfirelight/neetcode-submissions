class MinHeap:
    
    def __init__(self):
        self.store = []
        

    def push(self, val: int) -> None:
        self.store.append(val)
        self.bubble_up(len(self.store) - 1)


    def pop(self) -> int:
        if not self.store:
            return -1

        if len(self.store) == 1:
            return self.store.pop()

        top = self.store[0]
        bottom = self.store.pop()
        self.store[0] = bottom
        self.bubble_down(0)

        return top
        

    def top(self) -> int:
        return self.store[0] if self.store else -1


    def heapify(self, nums: List[int]) -> None:
        self.store = [] + nums
        for i in reversed(range(len(nums))):
            self.bubble_down(i)
        

    def bubble_up(self, index: int) -> None:
        if index == 0:
            return

        p_idx = self.parent(index)
        p_value = self.store[p_idx]
        value = self.store[index]

        if value < p_value:
            self.store[p_idx], self.store[index] = self.store[index], self.store[p_idx]
            return self.bubble_up(p_idx)



    def bubble_down(self, index: int) -> None:
        if index >= len(self.store):
            return

        value = self.store[index]

        l_index = self.left_child(index)
        if l_index >= len(self.store):
            return

        l_value = self.store[l_index]
        r_index = self.right_child(index)
        # no right element
        if r_index >= len(self.store):
            # check left element, swap if needed, and return
            if value > l_value:
                self.store[index], self.store[l_index] = self.store[l_index], self.store[index]
            return

        r_value = self.store[r_index]

        if l_value > r_value and value > r_value:
            self.store[index], self.store[r_index] = self.store[r_index], self.store[index]
            return self.bubble_down(r_index)

        elif r_value >= l_value and value > l_value:
            self.store[index], self.store[l_index] = self.store[l_index], self.store[index]
            return self.bubble_down(l_index)


    def parent(self, index: int) -> int:
        return (index - 1) // 2

    def left_child(self, index: int) -> int:
        return 2 * index + 1

    def right_child(self, index: int) -> int:
        return 2 * index + 2


        