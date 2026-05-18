graph={
    's':['a','b','d'],
    'a':['c'],
    'b':['d'],
    'c':['d','g'],
    'd':['g'],
    }
def bfs(graph,start,goal):          #bfs uses queue implemented the law of (fifo)
    visited=[]
    queue=[[start]]                  #first element in queue is 's'
    while queue:
        path= queue.pop(0)              #pop reverse the first element entered the queue
        node= path[-1]
        if node in visited:
            continue
        visited.append(node)
        if node==goal:
            return path
        else:
            adjacent_node=graph.get(node,[])
            for node2 in adjacent_node:
                newpath=path.copy()
                newpath.append(node2)
                queue.append(newpath)
solution=bfs(graph,'s','g')
print('slution is',solution)
   

def bfs(graph,start,goal):          #bfs uses queue implemented the law of (fifo)
    visited=[]
    stack=[[start]]                  #first element in stack is 's'
    while stack:
        path= stack.pop()              #pop reverse the first element entered the queue
        node= path[-1]
        if node in visited:
            continue
        visited.append(node)
        if node==goal:
            return path
        else:
            adjacent_node=graph.get(node,[])
            for node2 in adjacent_node:
                newpath=path.copy()
                newpath.append(node2)
                stack.append(newpath)
solution=bfs(graph,'s','g')
print('slution is',solution)
graph2={
    's':[('a',2),('b',3),('d',5)],
    'a':[('c',4)],
    'b':[('d',4)],
    'c':[('d',1),('g',2)],
    'd':[('g',5)],
    }