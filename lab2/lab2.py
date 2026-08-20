"""Combined Lab 2 programs.

This file contains the code from uniform_cost_search.py,
main_deliberative.py, hybrid.py, and block_cell_replan.py in that order.
The original files are intentionally unchanged.
"""


# ---------------------------------------------------------------------------
# uniform_cost_search.py — Uniform-Cost Search
# ---------------------------------------------------------------------------
import heapq

grid = [
    "S....",
    ".##..",
    "...#.",
    ".#..G"
]

# Cost of entering each cell
cost = [
    [1, 2, 2, 2, 2],
    [1, 9, 9, 2, 2],
    [1, 1, 1, 9, 2],
    [1, 9, 1, 1, 1]
]

rows = len(grid)
cols = len(grid[0])

# Find S and G
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S':
            start = (r, c)
        elif grid[r][c] == 'G':
            goal = (r, c)

directions = [
    (-1, 0, 'U'),
    (1, 0, 'D'),
    (0, -1, 'L'),
    (0, 1, 'R')
]

INF = float('inf')

# Minimum cost to reach each cell
distance = [
    [INF for _ in range(cols)]
    for _ in range(rows)
]

parent = {}
move_taken = {}

# Priority queue: (cost, row, column)
pq = []

distance[start[0]][start[1]] = 0
heapq.heappush(pq, (0, start[0], start[1]))

# Uniform-Cost Search
while pq:
    current_cost, r, c = heapq.heappop(pq)

    if current_cost != distance[r][c]:
        continue

    if (r, c) == goal:
        break

    for dr, dc, move in directions:
        nr = r + dr
        nc = c + dc

        if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#'):
            new_cost = current_cost + cost[nr][nc]

            if new_cost < distance[nr][nc]:
                distance[nr][nc] = new_cost
                parent[(nr, nc)] = (r, c)
                move_taken[(nr, nc)] = move
                heapq.heappush(pq, (new_cost, nr, nc))

# Reconstruct path
plan = []
current = goal

while current != start:
    plan.append(move_taken[current])
    current = parent[current]

plan.reverse()

print("Optimal plan:", plan)
print("Minimum total cost:", distance[goal[0]][goal[1]])


# ---------------------------------------------------------------------------
# main_deliberative.py — Deliberative Goal-Based Agent
# ---------------------------------------------------------------------------
from collections import deque

grid = [
    "S..#...",
    ".#.#...",
    ".#...#.",
    "...#..G"
]

rows = len(grid)
cols = len(grid[0])

# Find S and G
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S':
            start = (r, c)
        elif grid[r][c] == 'G':
            goal = (r, c)

# Directions
directions = [
    (-1, 0, 'U'),
    (1, 0, 'D'),
    (0, -1, 'L'),
    (0, 1, 'R')
]

# BFS
queue = deque([start])
visited = {start}

parent = {}
move_taken = {}

while queue:
    r, c = queue.popleft()

    if (r, c) == goal:
        break

    for dr, dc, move in directions:
        nr = r + dr
        nc = c + dc

        if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#' and (nr, nc) not in visited):
            visited.add((nr, nc))
            parent[(nr, nc)] = (r, c)
            move_taken[(nr, nc)] = move
            queue.append((nr, nc))

# Reconstruct path
plan = []
current = goal

while current != start:
    plan.append(move_taken[current])
    current = parent[current]

plan.reverse()

print("Planned actions:", plan)
print("Number of steps:", len(plan))

# Execute plan
current = start

print("\nExecution:")

for action in plan:
    r, c = current

    if action == 'U':
        r -= 1
    elif action == 'D':
        r += 1
    elif action == 'L':
        c -= 1
    elif action == 'R':
        c += 1

    current = (r, c)
    print(f"Action {action} -> {current}")

if current == goal:
    print("\nGoal reached successfully!")
else:
    print("\nGoal not reached.")


# ---------------------------------------------------------------------------
# hybrid.py — Hybrid Deliberative and Reactive Agent
# ---------------------------------------------------------------------------
grid = [
    list("S...."),
    list(".#P.."),
    list("....."),
    list(".#..G")
]

rows = len(grid)
cols = len(grid[0])

start = (0, 0)
goal = (3, 4)

directions = [
    (-1, 0, 'U'),
    (1, 0, 'D'),
    (0, -1, 'L'),
    (0, 1, 'R')
]


def bfs(grid, start, goal):
    queue = deque([start])
    visited = {start}
    parent = {}
    move_taken = {}

    while queue:
        r, c = queue.popleft()

        if (r, c) == goal:
            break

        for dr, dc, move in directions:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#' and grid[nr][nc] != 'P' and (nr, nc) not in visited):
                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                move_taken[(nr, nc)] = move
                queue.append((nr, nc))

    if goal not in visited:
        return []

    # Reconstruct path
    plan = []
    current = goal

    while current != start:
        plan.append(move_taken[current])
        current = parent[current]

    plan.reverse()
    return plan


def is_safe(grid, r, c):
    pit_directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in pit_directions:
        nr = r + dr
        nc = c + dc

        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 'P':
            return False

    return True


def next_position(current, action):
    r, c = current

    if action == 'U':
        r -= 1
    elif action == 'D':
        r += 1
    elif action == 'L':
        c -= 1
    elif action == 'R':
        c += 1

    return (r, c)


# Initial planning
current = start
plan = bfs(grid, current, goal)

print("Initial plan:", plan)
print("\nExecution:")

# Hybrid execution + re-planning
while current != goal:
    if not plan:
        print("No valid plan exists.")
        break

    action = plan.pop(0)
    next_pos = next_position(current, action)

    # Reactive rule blocks actions into cells adjacent to a pit.
    if not is_safe(grid, next_pos[0], next_pos[1]):
        print(f"\nReactive rule BLOCKED action {action} -> {next_pos}")
        print("Reason: next cell is adjacent to a pit.")

        # Update internal model and re-plan without moving.
        grid[next_pos[0]][next_pos[1]] = '#'
        print(f"Cell {next_pos} marked as BLOCKED (#)")

        plan = bfs(grid, current, goal)
        print("New plan from current position:", plan)
        continue

    current = next_pos
    print(f"Executed {action} -> {current}")

if current == goal:
    print("\nGoal reached safely!")
else:
    print("\nGoal could not be reached.")


# ---------------------------------------------------------------------------
# block_cell_replan.py — Re-planning After a World Change
# ---------------------------------------------------------------------------
grid = [
    list("S...."),
    list(".##.."),
    list("...#."),
    list(".#..G")
]

rows = len(grid)
cols = len(grid[0])

start = (0, 0)
goal = (3, 4)

directions = [
    (-1, 0, 'U'),
    (1, 0, 'D'),
    (0, -1, 'L'),
    (0, 1, 'R')
]


def bfs(grid, start, goal):
    queue = deque([start])
    visited = {start}
    parent = {}
    move_taken = {}

    while queue:
        r, c = queue.popleft()

        if (r, c) == goal:
            break

        for dr, dc, move in directions:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#' and (nr, nc) not in visited:
                visited.add((nr, nc))
                parent[(nr, nc)] = (r, c)
                move_taken[(nr, nc)] = move
                queue.append((nr, nc))

    # No path
    if goal not in visited:
        return []

    # Reconstruct path
    plan = []
    current = goal

    while current != start:
        plan.append(move_taken[current])
        current = parent[current]

    plan.reverse()
    return plan


def get_next_position(current, action):
    r, c = current

    if action == 'U':
        r -= 1
    elif action == 'D':
        r += 1
    elif action == 'L':
        c -= 1
    elif action == 'R':
        c += 1

    return (r, c)


# Initial planning
plan = bfs(grid, start, goal)
print("Initial plan:", plan)

# World changes: block a cell.
grid[3][2] = '#'
print("\nCell (3, 2) has been blocked.")

# Execution + re-planning
current = start

while current != goal:
    if not plan:
        print("No plan available!")
        break

    action = plan.pop(0)
    next_position = get_next_position(current, action)

    # Check whether action is possible.
    if grid[next_position[0]][next_position[1]] == '#':
        print(f"\nExecution failure at {next_position}")
        print("Re-planning...")

        plan = bfs(grid, current, goal)

        if not plan:
            print("No alternative path exists.")
            break

        print("New plan:", plan)
        continue

    current = next_position
    print(f"Executed {action} -> {current}")

if current == goal:
    print("\nGoal reached after re-planning!")
