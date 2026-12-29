
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        pre = [0] * n

        # Store prerequisites of each node
        for u, v in edges:
            pre[v] |= (1 << u)

        size = 1 << n

        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):

            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for i in range(n):

                # Node already processed
                if mask & (1 << i):
                    continue

                # Check if all prerequisites are processed
                if (mask & pre[i]) == pre[i]:

                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(dp[new_mask], profit)

        return dp[size - 1]
