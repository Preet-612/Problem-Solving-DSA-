class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        i = edges[0][0]
        j = edges[0][1]
        n = len(edges)
        count = 0
        total = 0
        for k in edges:
            if i in k:
                count += 1
            if j in k:
                total += 1
        
        if count == n:
            return i
        if total == n:
            return j
            
        
        
          