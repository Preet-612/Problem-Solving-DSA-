class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1

        # Step 1: Connect indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters by component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Step 3: Sort characters in each component
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 4: Build smallest string
        ans = []

        for i in range(n):
            root = find(i)
            ans.append(groups[root].pop())

        return "".join(ans)
