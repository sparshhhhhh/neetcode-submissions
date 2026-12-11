class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-n for n in stones]
        heapq.heapify(max_heap)
        while len(max_heap) > 1:
            s1 = -heapq.heappop(max_heap)
            s2 = -heapq.heappop(max_heap)
            if abs(s1-s2) != 0:
                heapq.heappush(max_heap, -abs(s1-s2))
        return -max_heap[0] if max_heap else 0