# This is a nice question. The idea is 1) always do the task with highest frequency (use a maxheap to find it) 2) after that, add that task's new frequency and it's availability time to a queue. 3) When availability time arrives, pop from the queuq and add it bavk to the heap.

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = {}
        for i in tasks:
            heap[i] = heap.get(i, 0) + 1


        heap = [num for num in heap.values()]
        heapq.heapify_max(heap)
        # print(heap)
        q = deque() # pairs of [cnt, idleTime]
        t = 0
        while heap or q:
            t += 1
            if heap:
                task = heapq.heappop_max(heap)
                
                if task > 1:
                    q.append([task - 1, t + n])

            if q and q[0][1] == t:
                heapq.heappush_max(heap, q.popleft()[0]) 
            # print(heap, q)
        return t

