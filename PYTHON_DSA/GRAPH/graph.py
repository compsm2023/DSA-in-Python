# implementing the graph data structure using Adjacency Matrix Implementation of graph

class Graph:
    def __init__(self,vno):
        self.vertex_count=vno
        self.adj_matrix=[[0]*vno for e in range(vno)]

    def add_edge(self,u,v,weight=1):
        if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
            self.adj_matrix[u][v]=weight
            self.adj_matrix[v][u]=weight
        else: 
            print("invalid vertex")

    def remove_edge(self,u,v):
        if 0<=u<self.vertex_count and 0<=v<self.vertex_count:  
            self.adj_matrix[u][v]=0
            self.adj_matrix[v][u]=0
        else:
            print("invalid vertex")
    
    def has_edge(self,u,v):
        if 0<=u<self.vertex_count and 0<=v<self.vertex_count:
            return self.adj_matrix[u][v]!=0
        else:
            print("invalid vertex")
    
    def print_adj_matrix(self):
        for row_list in self.adj_matrix:
            print(" ".join(map(str,row_list))) # str use for converting each value in the each list converting into string
            # for example :
            # map(str,[0,1,0,0,0])
            # str(0)->"0"
            # str(1)->"1"
            # str(0)->"0" like that each element into the matrix
            # finally  the map funtion map that string in to the list =>["0","1","0","0","0"]
            # and the "".join method return the list with space => 0 1 0 0 0 


    def BFS(self):
        q=[]
        q.append(self.vertex_count)
        v=[]
        for x in range(self.vertex_count):
            x=True
            v.append(x)
        while q is not None:
            n=q[-1]
            q.pop()

g = Graph(5)
g.add_edge(0,1)
g.add_edge(1,2)
g.add_edge(1,3)
g.add_edge(2,3)
g.add_edge(3,4)
g.print_adj_matrix()





        