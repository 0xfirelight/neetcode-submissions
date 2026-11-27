# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.qs(pairs, 0, len(pairs) - 1)

    def qs(self, pairs, start: int, end: int) -> List[Pairs]:
        if end - start + 1 <= 1:
            return pairs

        p = self.partition(pairs, start, end)
        self.qs(pairs, start, p-1)
        self.qs(pairs, p+1, end)

        return pairs

    def partition(self, pairs, start: int, end: int) -> int:
        pivot = pairs[end]
        lp = start

        for i in range(start, end):
            if pairs[i].key < pivot.key:
                pairs[lp], pairs[i] = pairs[i], pairs[lp]
                lp += 1

        pairs[end] = pairs[lp]
        pairs[lp] = pivot

        return lp

        


        