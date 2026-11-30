import heapq
from collections import Counter, deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
 
        
        # need a max heap of most frequent available tasks
        count = Counter(tasks)
        maxHeap = [-c for c in count.values()]
        heapq.heapify(maxHeap)

        # need a First In First Out queue
        q = deque()

        cycles = 0
        while maxHeap or q:
            cycles += 1

            if maxHeap:
                curr = heapq.heappop(maxHeap)
                remaining = abs(curr) - 1
                if remaining > 0:
                    q.append((remaining, cycles + n))
            
            if q:
                if q[0][1] == cycles:
                    remaining, _ = q.popleft()
                    heapq.heappush(maxHeap, -remaining)
            
        return cycles

            

