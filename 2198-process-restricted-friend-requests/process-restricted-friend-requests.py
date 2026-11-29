
class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rx, ry = find(x), find(y)

            if rx == ry:
                return

            if rank[rx] < rank[ry]:
                rx, ry = ry, rx

            parent[ry] = rx

            if rank[rx] == rank[ry]:
                rank[rx] += 1

        ans = []

        for u, v in requests:
            ru, rv = find(u), find(v)

            if ru == rv:
                ans.append(True)
                continue

            valid = True

            for a, b in restrictions:
                ra, rb = find(a), find(b)

                if (ra == ru and rb == rv) or \
                   (ra == rv and rb == ru):
                    valid = False
                    break

            if valid:
                union(ru, rv)

            ans.append(valid)

        return ans
