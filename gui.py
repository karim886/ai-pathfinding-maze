import tkinter as tk #library that i can make the window by it
from collections import deque   #to create queue that will be used in bfs algorithm
import heapq    # to create priorty queue that will be used in greedy best first search algorithm
import time     # to make a delaying time in executing algorithms


# Maze Matrix 2D (5,7)
maze = [
    [0, 1, 0, 0, 0,1,0],
    [0, 1, 0, 1, 0,0,0],
    [0, 0, 0, 1, 1,1,0],
    [1, 1, 0, 0, 0,1,0],
    [0, 0, 0, 1, 0,0,0]
]

ROWS = len(maze)
COLS = len(maze[0])

start = (0, 0)
goal = (2, 6)
cell_size = 100 #in pixel

# Window Design

root = tk.Tk()
root.title("Maze Solver - BFS | DFS | Greedy")

canvas = tk.Canvas(root, width=COLS*cell_size, height=ROWS*cell_size)  #control the size of squares
canvas.pack() #display sqaures on the screen

rectangles = {} # to store cells paths to chande its color easily


# Draw Maze

def draw_maze():
    for r in range(ROWS):
        for c in range(COLS):
            x1 = c * cell_size
            y1 = r * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size

            color = "white"
            if maze[r][c] == 1:
                color = "black"
            elif (r, c) == start:
                color = "green"
            elif (r, c) == goal:
                color = "red"

            rect = canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="gray"
            )
            rectangles[(r, c)] = rect

draw_maze()


# Reset Maze
def reset_maze():
    canvas.delete("all")
    rectangles.clear()
    draw_maze()


# Helper Functions

def get_neighbors(cell):            
    r, c = cell
    #directions(down,up,right,left)
    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    neighbors = [] #neighbor list
    """change in movement"""
    for dr, dc in moves:
        nr, nc = r + dr, c + dc         #calculation of new neighbor
        if 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] == 0:       #the backbone of the program prevent going out of the maze and crashing
            neighbors.append((nr, nc))

    return neighbors
#for greedy algorithm
def heuristic(cell, goal):
    # Manhattan Distance =verical+horizntal
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])
#take the final path depend on the algorithm then colored it with delay 0.3sec
def animate_path(path, color):
    for cell in path:
        if cell != start and cell != goal:
            canvas.itemconfig(rectangles[cell], fill=color)
            root.update()
            time.sleep(0.3)


# BFS Algorithm

def bfs():
    reset_maze()

    queue = deque([start]) #fifo
    visited = set([start])
    parent = {start: None} #define cell before the current cell

    while queue:
        cell = queue.popleft()
        if cell == goal:
            break

        for n in get_neighbors(cell):
            if n not in visited:
                visited.add(n)
                parent[n] = cell
                queue.append(n)

    path = []
    fpath = goal
    while fpath is not None:
        path.append(fpath)
        fpath = parent.get(fpath)
    path.reverse()

    animate_path(path, "blue")

# DFS Algorithm

def dfs():
    reset_maze()

    stack = [start] #lifo
    visited = set([start])
    parent = {start: None}

    while stack:
        cell = stack.pop()
        if cell == goal:
            break

        for n in get_neighbors(cell):
            if n not in visited:
                visited.add(n)
                parent[n] = cell
                stack.append(n)

    path = []
    fpath = goal
    while fpath is not None:
        path.append(fpath)
        fpath = parent.get(fpath)
    path.reverse()

    animate_path(path, "orange")


# Greedy Best-First Search

def greedy():
    reset_maze()

    pq = []
    heapq.heappush(pq, (heuristic(start, goal), start))

    visited = set([start])
    parent = {start: None}

    while pq:
        _, cell = heapq.heappop(pq)
        if cell == goal:
            break

        for n in get_neighbors(cell):
            if n not in visited:
                visited.add(n)
                parent[n] = cell
                heapq.heappush(pq, (heuristic(n, goal), n))

    path = []
    fpath = goal
    while fpath is not None:
        path.append(fpath)
        fpath = parent.get(fpath)
    path.reverse()

    animate_path(path, "purple")


# Buttons

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Run BFS", command=bfs, width=10).pack(side="left", padx=10)
tk.Button(btn_frame, text="Run DFS", command=dfs, width=10).pack(side="left", padx=10)
tk.Button(btn_frame, text="Run Greedy", command=greedy, width=12).pack(side="left", padx=10)
tk.Button(btn_frame, text="Reset", command=reset_maze, width=10).pack(side="left", padx=10)

root.mainloop()
