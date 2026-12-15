import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        origin = [0,0]
        for p in points:
            d = self.distance(origin, p)
            heapq.heappush(distances, (d, p))
        
        res = []
        for _ in range(k):
            res.append(heapq.heappop(distances)[1])

        return res

        
    def distance(self, point_a: List[int], point_b: List[int]) -> int:
        return math.sqrt(math.pow(point_a[0] - point_b[0], 2) + math.pow(point_a[1] - point_b[1], 2))