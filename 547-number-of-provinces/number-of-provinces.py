class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        seen = set()
        count = 0

        def dfs(city):
            seen.add(city) # add the visited graph node
            for i, j in enumerate(isConnected[city]):
                if j and i not in seen:
                    dfs(i)

        for i in range(len(isConnected)):

            if i not in seen:
                dfs(i)

                count +=1

        return count


