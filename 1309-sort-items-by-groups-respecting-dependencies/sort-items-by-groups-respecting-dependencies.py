
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        groupItems = [[] for _ in range(m)]

        for i in range(n):
            groupItems[group[i]].append(i)

        groupGraph = defaultdict(list)
        itemGraph = defaultdict(list)

        groupIn = [0] * m
        itemIn = [0] * n

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    itemGraph[j].append(i)
                    itemIn[i] += 1
                else:
                    groupGraph[group[j]].append(group[i])
                    groupIn[group[i]] += 1

        def topo(graph, indegree, nodes):
            q = deque(x for x in nodes if indegree[x] == 0)
            res = []

            while q:
                u = q.popleft()
                res.append(u)

                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return res

        groups = topo(groupGraph, groupIn, range(m))

        if len(groups) != m:
            return []

        ans = []

        for g in groups:
            items = groupItems[g]
            order = topo(itemGraph, itemIn, items)

            if len(order) != len(items):
                return []

            ans.extend(order)

        return ans
