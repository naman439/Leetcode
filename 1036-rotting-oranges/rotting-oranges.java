import java.util.*;

class Solution {
    public int orangesRotting(int[][] grid) {

        if (grid.length == 0)
            return 0;

        int m = grid.length;
        int n = grid[0].length;

        int days = 0;
        int tot = 0;
        int cnt = 0;

        Queue<int[]> rotten = new LinkedList<>();

        // Count oranges and store initially rotten oranges
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {

                if (grid[i][j] != 0)
                    tot++;

                if (grid[i][j] == 2)
                    rotten.offer(new int[]{i, j});
            }
        }

        int[] dx = {0, 0, 1, -1};
        int[] dy = {1, -1, 0, 0};

        while (!rotten.isEmpty()) {

            int k = rotten.size();
            cnt += k;

            while (k-- > 0) {

                int[] curr = rotten.poll();

                int x = curr[0];
                int y = curr[1];

                for (int i = 0; i < 4; i++) {

                    int nx = x + dx[i];
                    int ny = y + dy[i];

                    if (nx < 0 || ny < 0 || nx >= m || ny >= n ||
                        grid[nx][ny] != 1)
                        continue;

                    grid[nx][ny] = 2;

                    rotten.offer(new int[]{nx, ny});
                }
            }

            if (!rotten.isEmpty())
                days++;
        }

        return tot == cnt ? days : -1;
    }
}