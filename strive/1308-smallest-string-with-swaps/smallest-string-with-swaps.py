class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        def find(node :int) -> int:
            if parent[node] != node:
                parent[node] = find(parent[node])
            return parent[node]
        n = len(s)
        parent = list(range(n))

        for index_a,index_b in pairs:
            root  =  find(index_a)
            parent[root] = find(index_b)


        component_char = defaultdict(list)
        for index, char in enumerate(s):
            root = find(index)
            component_char[root].append(char)

        for root in component_char.keys():
            component_char[root].sort(reverse=True)

        result = []
        for index in range(n):
            root = find(index)
            result.append(component_char[root].pop())
        
        return "".join(result)

