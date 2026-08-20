import copy
import random

env_state = {
    "location_A": "dirty",
    "location_B": "clean"
}

agent_location = "location_A"
cumulative_reward = 0

# internal memory
model = {
    "location_A": "unknown",
    "location_B": "unknown"
}


def percept(location):
    return {"location": location, "status": env_state[location]}


def execute(per):
    global agent_location
    global cumulative_reward

    location = per["location"]
    status = per["status"]

    # update memory
    model[location] = status

    # if everything known clean -> NoOp
    if model["location_A"] == "clean" and model["location_B"] == "clean":
        cumulative_reward += 1
        return "NoOp"

    if status == "dirty":
        env_state[location] = "clean"
        model[location] = "clean"
        cumulative_reward -= 1
        return "Suck"

    if agent_location == "location_A":
        agent_location = "location_B"
    else:
        agent_location = "location_A"

    cumulative_reward += 1
    return "Move"


for step in range(20):
    p = percept(agent_location)
    action = execute(p)

    print(f"Step {step + 1}: Action={action}, Location={agent_location}, Reward={cumulative_reward}")


# --------------------------
# only percept and execute
# +1 for clean, -1 for dirty

env_state = {
    "location_A": "dirty",
    "location_B": "clean"
}

agent_location = "location_A"
cumulative_reward = 0


def percept(location):
    return {"location": location, "status": env_state[location]}


def execute(action):
    global agent_location
    global cumulative_reward

    if percept(agent_location)["status"] == "dirty":
        env_state[agent_location] = "clean"
        action = "clean"
        cumulative_reward -= 1
        return -1  # -1 for cleaning
    else:
        if agent_location == "location_A":
            agent_location = "location_B"
        else:
            agent_location = "location_A"
        cumulative_reward += 1
        return +1  # +1 for moving


# run the agent for 20 steps
for step in range(20):
    current_percept = percept(agent_location)
    action_result = execute(current_percept)
    print(
        f"Step {step + 1}: Location: {agent_location}, "
        f"Status: {current_percept['status']}, Cumulative Reward: {cumulative_reward}"
    )


# ---------------------------------------------------------------------------
#Vacuum Agent with Random New Dirt
# ---------------------------------------------------------------------------

env_state = {
    "location_A": "dirty",
    "location_B": "clean"
}

agent_location = "location_A"
cumulative_reward = 0


def percept(location):
    return {"location": location, "status": env_state[location]}


def add_new_dirt():
    for room in env_state:
        if env_state[room] == "clean":
            if random.random() < 0.1:
                env_state[room] = "dirty"


def execute(per):
    global agent_location
    global cumulative_reward

    if per["status"] == "dirty":
        env_state[agent_location] = "clean"
        cumulative_reward -= 1
        action = "Suck"
    else:
        if agent_location == "location_A":
            agent_location = "location_B"
        else:
            agent_location = "location_A"

        cumulative_reward += 1
        action = "Move"

    add_new_dirt()
    return action


for step in range(20):
    p = percept(agent_location)
    action = execute(p)

    print(f"Step {step + 1}: Action={action}, Location={agent_location}, Reward={cumulative_reward}, State={env_state}")


# ---------------------------------------------------------------------------
# Five-Cell Corridor Vacuum Agent
# ---------------------------------------------------------------------------
N = 5
agent_location = 0
direction = 1
cumulative_reward = 0
env_state = {}

for i in range(N):
    env_state[i] = random.choice(["clean", "dirty"])


def percept(location):
    return {"location": location, "status": env_state[location]}


def execute(per):
    global agent_location
    global direction
    global cumulative_reward

    if per["status"] == "dirty":
        env_state[agent_location] = "clean"
        cumulative_reward -= 1
        return "Suck"

    next_location = agent_location + direction

    if next_location >= N:
        direction = -1
        next_location = N - 2

    elif next_location < 0:
        direction = 1
        next_location = 1

    agent_location = next_location
    cumulative_reward += 1
    return "Move"


for step in range(20):
    p = percept(agent_location)
    action = execute(p)

    print(f"Step {step + 1}: Action={action}, Location={agent_location}, Reward={cumulative_reward}")
