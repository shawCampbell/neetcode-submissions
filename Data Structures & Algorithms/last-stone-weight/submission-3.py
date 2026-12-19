class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-s for s in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            s1, s2 = heapq.heappop(maxHeap), heapq.heappop(maxHeap)
            heapq.heappush(maxHeap, s1 - s2)
        
        return -maxHeap[0] if maxHeap else 0