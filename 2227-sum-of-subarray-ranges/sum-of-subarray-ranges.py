class Solution:

    def solveMin1(self, arr, n):
        st = []

        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] >= arr[i]:
                st.pop()

            self.nse[i] = st[-1] if st else n

            st.append(i)

    def solveMin2(self, arr, n):
        st = []

        for i in range(n):
            while st and arr[st[-1]] > arr[i]:
                st.pop()

            self.pse[i] = st[-1] if st else -1

            st.append(i)

    def sumSubarrayMins(self, arr):
        n = len(arr)

        self.nse = [n] * n
        self.pse = [-1] * n

        self.solveMin1(arr, n)
        self.solveMin2(arr, n)

        total = 0

        for i in range(n):
            left = i - self.pse[i]
            right = self.nse[i] - i

            total += left * right * arr[i]

        return total

    def solveMax1(self, arr, n):
        st = []

        for i in range(n - 1, -1, -1):
            while st and arr[st[-1]] <= arr[i]:
                st.pop()

            self.nseMax[i] = st[-1] if st else n

            st.append(i)

    def solveMax2(self, arr, n):
        st = []

        for i in range(n):
            while st and arr[st[-1]] < arr[i]:
                st.pop()

            self.pseMax[i] = st[-1] if st else -1

            st.append(i)

    def sumSubarrayMaxs(self, arr):
        n = len(arr)

        self.nseMax = [n] * n
        self.pseMax = [-1] * n

        self.solveMax1(arr, n)
        self.solveMax2(arr, n)

        total = 0

        for i in range(n):
            left = i - self.pseMax[i]
            right = self.nseMax[i] - i

            total += left * right * arr[i]

        return total

    def subArrayRanges(self, nums):
        return self.sumSubarrayMaxs(nums) - self.sumSubarrayMins(nums)
