class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(g):
            ans = 0
            prev = [0] * n                      # dp values of the row below
            for i in range(m - 1, -1, -1):
                cur = [0] * n
                for j in range(n):
                    if g[i][j]:
                        if j == 0 or j == n - 1:
                            cur[j] = 1          # an edge cell cannot widen below it
                        else:
                            cur[j] = 1 + min(prev[j - 1], prev[j], prev[j + 1])
                            ans += cur[j] - 1   # heights 2..dp are all valid pyramids
                prev = cur
            return ans

        # pyramids (apex on top) + inverse pyramids (flip the grid upside down)
        return count(grid) + count(grid[::-1])