
class Solution:
    def countPyramids(self, grid):
        m, n = len(grid), len(grid[0])

        def count(grid):
            ans = 0

            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if grid[i][j] == 1:
                        grid[i][j] = 1 + min(
                            grid[i + 1][j - 1],
                            grid[i + 1][j],
                            grid[i + 1][j + 1]
                        )

                        ans += grid[i][j] - 1

            return ans

        ans = count([row[:] for row in grid])

        grid.reverse()
        ans += count(grid)

        return ans
