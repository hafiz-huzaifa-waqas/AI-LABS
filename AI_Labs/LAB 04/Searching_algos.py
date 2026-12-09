# AI Assignment - Search Algorithms Demo
# Algorithms: Random Search, Random Search (Closed List), Random Search (Open List),
#             Uniform Cost Search, Breadth First Search, Depth First Search

import random

# The same graph is used for ALL algorithms so we can compare them.
# Each node has neighbours and the cost of the edge to each neighbour.
graph = {
    'A': {'B': 2, 'C': 5},
    'B': {'A': 2, 'D': 4, 'E': 7},
    'C': {'A': 5, 'F': 3},
    'D': {'B': 4, 'G': 6},
    'E': {'B': 7, 'G': 1},
    'F': {'C': 3, 'G': 8},
    'G': {'D': 6, 'E': 1, 'F': 8}
}

MAX_STEPS = 30  # random search with no memory could go on forever, so we stop here


def print_graph():
    print("\nGraph (node: neighbour(cost)):")
    for node in graph:
        line = ""
        for neighbour in graph[node]:
            line = line + neighbour + "(" + str(graph[node][neighbour]) + ") "
        print("  " + node + ": " + line)


def get_path_cost(path):
    # add up the edge costs along the path
    total = 0
    for i in range(len(path) - 1):
        total = total + graph[path[i]][path[i + 1]]
    return total


def show_result(visited, path):
    print("\nNodes visited in order:", visited)
    if path == []:
        print("No path found.")
    else:
        print("Final path:", " -> ".join(path))
        print("Path cost:", get_path_cost(path))


# ---------------------------------------------------------------
# 1. Random Search (no memory at all)
# ---------------------------------------------------------------
def random_search(start, goal):
    current = start
    visited = [current]
    path = [current]
    steps = 0

    while current != goal and steps < MAX_STEPS:
        neighbours = list(graph[current].keys())
        current = random.choice(neighbours)   # pick any neighbour randomly
        visited.append(current)
        path.append(current)
        steps = steps + 1

    if current != goal:
        print("\nGoal not found in", MAX_STEPS, "steps (it kept wandering).")
        return visited, []
    return visited, path


# ---------------------------------------------------------------
# 2. Random Search with Closed List
# ---------------------------------------------------------------
def random_search_closed(start, goal):
    closed = []          # nodes we already visited
    current = start
    path = []

    while True:
        closed.append(current)
        path.append(current)

        if current == goal:
            return closed, path

        # only choose neighbours that are NOT in the closed list
        choices = []
        for n in graph[current]:
            if n not in closed:
                choices.append(n)

        if choices == []:
            print("\nStuck! Every neighbour was already visited (dead end).")
            return closed, []

        current = random.choice(choices)


# ---------------------------------------------------------------
# 3. Random Search with Open List
# ---------------------------------------------------------------
def random_search_open(start, goal):
    open_list = [start]      # nodes found but not explored yet
    closed = []              # nodes already explored
    parent = {start: None}   # remembers how we reached each node

    while open_list != []:
        current = random.choice(open_list)   # pick a RANDOM node from open list
        open_list.remove(current)
        closed.append(current)

        if current == goal:
            # build the path by going back through the parents
            path = []
            node = goal
            while node is not None:
                path.insert(0, node)
                node = parent[node]
            return closed, path

        for n in graph[current]:
            if n not in closed and n not in open_list:
                open_list.append(n)
                parent[n] = current

    return closed, []


# ---------------------------------------------------------------
# 4. Uniform Cost Search (always expand the cheapest path so far)
# ---------------------------------------------------------------
def uniform_cost_search(start, goal):
    open_list = [[0, start, [start]]]   # each item: [cost so far, node, path]
    closed = []
    visited = []

    while open_list != []:
        # find the item with the lowest cost
        best = open_list[0]
        for item in open_list:
            if item[0] < best[0]:
                best = item
        open_list.remove(best)

        cost = best[0]
        node = best[1]
        path = best[2]

        if node in closed:
            continue
        closed.append(node)
        visited.append(node)

        if node == goal:
            return visited, path

        for n in graph[node]:
            if n not in closed:
                new_cost = cost + graph[node][n]
                open_list.append([new_cost, n, path + [n]])

    return visited, []


# ---------------------------------------------------------------
# 5. Breadth First Search (uses a queue: first in, first out)
# ---------------------------------------------------------------
def breadth_first_search(start, goal):
    queue = [[start]]        # queue of paths
    visited = [start]
    explored = []

    while queue != []:
        path = queue.pop(0)  # take from the FRONT of the queue
        node = path[-1]
        explored.append(node)

        if node == goal:
            return explored, path

        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                queue.append(path + [n])   # add to the BACK of the queue

    return explored, []


# ---------------------------------------------------------------
# 6. Depth First Search (uses a stack: last in, first out)
# ---------------------------------------------------------------
def depth_first_search(start, goal):
    stack = [[start]]        # stack of paths
    visited = []

    while stack != []:
        path = stack.pop()   # take from the TOP of the stack
        node = path[-1]

        if node in visited:
            continue
        visited.append(node)

        if node == goal:
            return visited, path

        # reversed so that alphabetical order is explored first
        neighbours = sorted(graph[node].keys())
        neighbours.reverse()
        for n in neighbours:
            if n not in visited:
                stack.append(path + [n])

    return visited, []


# ---------------------------------------------------------------
# Menu and main program
# ---------------------------------------------------------------
def get_node(message):
    while True:
        node = input(message).strip().upper()
        if node in graph:
            return node
        print("Invalid node. Choose from:", list(graph.keys()))


def show_menu():
    print("\n================= SEARCH ALGORITHMS MENU ==================")
    print("1. Random Search")
    print("2. Random Search with Closed List")
    print("3. Random Search with Open List")
    print("4. Uniform Cost Search (UCS)")
    print("5. Breadth First Search (BFS)")
    print("6. Depth First Search (DFS)")
    print("7. Show graph")
    print("0. Exit")


def main():
    print_graph()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Goodbye!......... Terminated!")
            break
        elif choice == "7":
            print_graph()
            continue
        elif choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice, please try again.")
            continue

        start = get_node("Enter start node: ")
        goal = get_node("Enter goal node: ")

        if choice == "1":
            print("\n--- Random Search ---")
            visited, path = random_search(start, goal)
        elif choice == "2":
            print("\n--- Random Search with Closed List ---")
            visited, path = random_search_closed(start, goal)
        elif choice == "3":
            print("\n--- Random Search with Open List ---")
            visited, path = random_search_open(start, goal)
        elif choice == "4":
            print("\n--- Uniform Cost Search ---")
            visited, path = uniform_cost_search(start, goal)
        elif choice == "5":
            print("\n--- Breadth First Search ---")
            visited, path = breadth_first_search(start, goal)
        elif choice == "6":
            print("\n--- Depth First Search ---")
            visited, path = depth_first_search(start, goal)

        show_result(visited, path)


main()