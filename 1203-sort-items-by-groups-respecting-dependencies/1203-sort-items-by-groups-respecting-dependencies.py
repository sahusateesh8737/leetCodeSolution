from collections import deque, defaultdict

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # Step 1: akele items (-1) ko unki apni nayi team do
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: item graph aur group graph banao
        item_graph = defaultdict(list)
        item_indeg = [0] * n
        group_graph = defaultdict(list)
        group_indeg = [0] * m

        for cur in range(n):
            for prev in beforeItems[cur]:
                item_graph[prev].append(cur)
                item_indeg[cur] += 1
                if group[prev] != group[cur]:
                    group_graph[group[prev]].append(group[cur])
                    group_indeg[group[cur]] += 1

        # Step 3: Kahn's topological sort
        def topo(total, graph, indeg):
            q = deque([x for x in range(total) if indeg[x] == 0])
            order = []
            while q:
                x = q.popleft()
                order.append(x)
                for nxt in graph[x]:
                    indeg[nxt] -= 1
                    if indeg[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == total else []  # cycle mila to khaali

        item_order = topo(n, item_graph, item_indeg)
        if not item_order:
            return []
        group_order = topo(m, group_graph, group_indeg)
        if not group_order:
            return []

        # Step 4: items ko unki team ki bucket mein daalo, phir teams ko order mein jodo
        buckets = defaultdict(list)
        for item in item_order:
            buckets[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(buckets[g])
        return result