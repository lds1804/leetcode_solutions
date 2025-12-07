class UnionFind():
    def __init__(self, total_cells):
        self.parent  = [-1]*total_cells
        self.rank = [0]*total_cells
        self.island_count = 0

    def find(self, node):
        if(self.parent[node]!= node):
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    
    def union(self, nodeA, nodeB):

        rootA = self.find(nodeA)
        rootB = self.find(nodeB)
    
        if (rootA == rootB):
            return
        
        if( self.rank[rootA] < self.rank[rootB]):
            self.parent[rootA] = rootB
        elif( self.rank[rootB] < self.rank[rootA]):
            self.parent[rootB] = rootA
        else:
            self.parent[rootB] = rootA
            self.rank[rootA] += 1

        self.island_count -= 1

class Solution:
    def numIslands2(self, m: int, n: int, positions: List[List[int]]) -> List[int]:
        result = []
        uf = UnionFind(m*n)

        island = [ [0]*n for i in range(m) ]


        def get_id(y, x):                                                                                                   
            return y*n + x

        # directions to sum
        directions = [ (0,1), (0, -1), (1, 0), (-1, 0)]


        for y, x in positions:

            if ( y < m and x < n and  island[y][x] == 1):
                result.append(uf.island_count)
                continue
            
            island[y][x] = 1

            new_node_id = get_id(y,x)
            uf.parent[new_node_id] = new_node_id
            uf.island_count += 1

            #Check nei
            for dy, dx in directions:
                neigh_y = y + dy
                neigh_x = x + dx

                if ( 0 <= neigh_y < m and  0 <= neigh_x < n):
                    if(island[neigh_y][neigh_x] == 1):
                        nei_id = get_id( neigh_y, neigh_x )
                        uf.union( nei_id, new_node_id)

            result.append(uf.island_count)
        
        return result