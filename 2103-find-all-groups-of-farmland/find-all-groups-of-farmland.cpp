class Solution {
public:

    // int n = 0, m = 0;

    int dxy[4][2] = {{-1, 0}, {0, -1}, {0, 1}, {1, 0}};

    bool isvalid(int x, int y, int n, int m) {
        return x >= 0 && x < n && y >= 0 && y < m;
    }

    void dfs(vector<vector<int>>& land, vector<vector<bool>> &visited, int x, int y, int &row2, int &col2, int n, int m) {
        visited[x][y] = true;

        row2 = max(row2, x);
        col2 = max(col2, y);

        for (auto dir : dxy) {
            int nx = x + dir[0];
            int ny = y + dir[1];

            if(isvalid(nx, ny, n, m) && !visited[nx][ny] && land[nx][ny] == 1) {
                dfs(land, visited, nx, ny, row2, col2, n, m);
            }
        } 
    }

    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int n = land.size();
        int m = land[0].size();

        vector<vector<bool>> visited(n, vector<bool> (m, false));
        vector<vector<int>> ans;

        for(int row1 = 0; row1 < n; row1++) {
            for(int col1 = 0; col1 < m; col1++) {
                if(land[row1][col1] && !visited[row1][col1]) {
                    int row2 = 0, col2 = 0;
                    dfs(land, visited, row1, col1, row2, col2, n, m);

                    ans.push_back({row1, col1, row2, col2});
                }
            }
        }

        return ans;
    }
};