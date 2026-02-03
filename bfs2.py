from collections import deque

# Initial and goal states
initial_state = ("door", "floor", "window", False)
goal_state = ("middle", "box", "middle", True)

positions = ["door", "window", "middle"]

def successors(state):
    monkey, status, box, banana = state
    result = []

    # Walk
    if status == "floor":
        for p in positions:
            if p != monkey:
                new_state = (p, status, box, banana)
                result.append((new_state, f"Walk from {monkey} to {p}"))

    # Push box
    if status == "floor" and monkey == box:
        for p in positions:
            if p != monkey:
                new_state = (p, status, p, banana)
                result.append((new_state, f"Push box from {monkey} to {p}"))

    # Climb box
    if status == "floor" and monkey == box:
        new_state = (monkey, "box", box, banana)
        result.append((new_state, "Climb onto box"))

    # Grab banana
    if monkey == "middle" and box == "middle" and status == "box":
        new_state = (monkey, status, box, True)
        result.append((new_state, "Grab banana"))

    return result

def bfs():
    queue = deque()
    queue.append((initial_state, []))
    visited = set([initial_state])

    while queue:
        state, actions = queue.popleft()

        if state == goal_state:
            return actions, state

        for next_state, action in successors(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, actions + [action]))

    return None, None

actions, final_state = bfs()

print("Solution Steps:")
for i, act in enumerate(actions, 1):
    print(f"{i}. {act}")

print("\nFinal State:", final_state)
