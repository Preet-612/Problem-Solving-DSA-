
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build group and item graphs
        group_adj = [set() for _ in range(m)]
        group_indegree = [0] * m

        item_adj = [[] for _ in range(n)]
        item_indegree = [0] * n

        groups = [[] for _ in range(m)]

        for i in range(n):
            groups[group[i]].append(i)

            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    item_adj[prev].append(i)
                    item_indegree[i] += 1

                else:
                    if group[i] not in group_adj[group[prev]]:
                        group_adj[group[prev]].add(group[i])
                        group_indegree[group[i]] += 1

        # Topological sort of groups
        q = deque()

        for i in range(m):
            if group_indegree[i] == 0:
                q.append(i)

        group_order = []

        while q:
            node = q.popleft()
            group_order.append(node)

            for nei in group_adj[node]:
                group_indegree[nei] -= 1

                if group_indegree[nei] == 0:
                    q.append(nei)

        if len(group_order) != m:
            return []

        # Topological sort of items within each group
        ans = []

        for g in group_order:
            q = deque()

            for item in groups[g]:
                if item_indegree[item] == 0:
                    q.append(item)

            count = 0

            while q:
                node = q.popleft()
                ans.append(node)
                count += 1

                for nei in item_adj[node]:
                    item_indegree[nei] -= 1

                    if item_indegree[nei] == 0:
                        q.append(nei)

            if count != len(groups[g]):
                return []

        return ans
