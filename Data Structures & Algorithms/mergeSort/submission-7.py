# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.msort(pairs, 0, len(pairs))
    
    def msort(self, pairs: List[Pair], start: int, end: int) -> List[Pair]:
        if end - start <= 1:
            return pairs

        mid =  start  + (end - start) // 2

        # sort left
        self.msort(pairs, start, mid)
        left = pairs[start:mid]

        # sort right 
        self.msort(pairs, mid, end)
        right = pairs[mid:end]

        # merge
        lp = 0
        rp = 0
        i = start
        while lp < len(left) and rp < len(right):
            if left[lp].key <= right[rp].key:
                pairs[i] = left[lp]
                lp += 1
            else:
                pairs[i] = right[rp]
                rp += 1
            i += 1

        # gather the rest
        while lp < len(left):
            pairs[i] = left[lp]
            lp += 1
            i += 1
            
        while rp < len(right):
            pairs[i] = right[rp]
            rp += 1
            i += 1

        return pairs
                


