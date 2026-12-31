'''There is an undirected star graph consisting of n nodes labeled from 1 to n. A star graph is a graph where there is one center node and exactly n - 1 edges that connect the center node with every other node.

You are given a 2D integer array edges where each edges[i] = [ui, vi] indicates that there is an edge between the nodes ui and vi. Return the center of the given star graph.

 

Example 1:


Input: edges = [[1,2],[2,3],[4,2]]
Output: 2
Explanation: As shown in the figure above, node 2 is connected to every other node, so 2 is the center.

Example 2:

Input: edges = [[1,2],[5,1],[1,3],[1,4]]
Output: 1'''



class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        f = {}
        for u, v in edges:
            if u not in f and v in f:
                f[u] = 1
                f[v] += 1
            elif u in f and v not in f:
                f[u] += 1
                f[v] = 1
            elif u not in f and v not in f:
                f[u] = 1
                f[v] = 1
            elif u in f and v in f:
                f[u] += 1
                f[v] += 1
        ans = 0
        m = 0
        for i in f:
            if f[i] > m:
                m = f[i]
                ans = i
        return ans

Solution = Solution()
edges = []
for _ in range(int(input("Enter the number of edges: "))):
    edge = list(map(int, input("Enter the edge nodes separated by space: ").split()))
    edges.append(edge)
print(Solution.findCenter(edges))