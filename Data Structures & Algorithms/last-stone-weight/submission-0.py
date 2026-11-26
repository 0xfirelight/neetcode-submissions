import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        return self.last_weight(stones)

    def last_weight(self, stones: List[int]) -> int:
        heap = stones[:]
        heapq.heapify_max(heap)

        while len(heap) > 1:
            a, b = heapq.heappop_max(heap), heapq.heappop_max(heap)
            res = self.smash(a, b)
            if  res != 0:
                heapq.heappush_max(heap, res)

        return heap[0] if heap else 0



    def smash(self, stone_a: int, stone_b: int) -> int:
        if stone_a == stone_b: 
            return 0
        if stone_a < stone_b: 
            return stone_b - stone_a
        else:
            return stone_a - stone_b
            

        