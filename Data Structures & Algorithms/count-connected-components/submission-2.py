class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adj = {i:[] for i in range(n)}

        visit = set()

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)

        def dfs(node):
            for no in adj[node]:
                if no not in visit:
                    visit.add(no)
                    dfs(no)
        
        res = 0

        for no in range(n):
            if no not in visit:
                visit.add(no)
                dfs(no)
                res+=1

        return res
        