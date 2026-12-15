class Solution:

    def __init__(self):
        self.dirs = [(-1, 0), (0, -1), (0, 1), (1, 0)]

        self.row2, self.col2 = 0, 0

    def valid(self, x: int, y: int, n: int, m: int) -> bool:
        return 0 <= x < n and 0 <= y < m

    def dfs(self, land: list[list[int]], visited: list[list[bool]], x: int, y: int, n: int, m: int):

        visited[x][y] = True

        self.row2 = max(self.row2, x)
        self.col2 = max(self.col2, y)

        for dir in self.dirs:
            nx, ny = x + dir[0], y + dir[1]

            if (self.valid(nx, ny, n, m) and not visited[nx][ny] and land[nx][ny] == 1):
                self.dfs(land, visited, nx, ny, n, m)


    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        n = len(land)
        m = len(land[0])

        visited = [[False] * m for _ in range(n)]
        ans = []

        for row1 in range(n):
            for col1 in range(m):
                if land[row1][col1] == 1 and not visited[row1][col1]:
                    self.row2, self.col2 = 0, 0

                    self.dfs(land, visited, row1, col1, n, m)

                    ans.append([row1, col1, self.row2, self.col2])

        return ans



        
        