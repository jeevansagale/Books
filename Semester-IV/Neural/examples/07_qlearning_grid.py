#!/usr/bin/env python3
"""Tabular Q-learning on a deterministic 4x4 grid world."""
from __future__ import annotations
import numpy as np

N = 4
ACTIONS = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
START, GOAL = (0, 0), (3, 3)


def step(state, action):
    dr, dc = ACTIONS[action]
    nxt = (min(max(state[0] + dr, 0), N - 1), min(max(state[1] + dc, 0), N - 1))
    done = nxt == GOAL
    reward = 1.0 if done else -0.02
    return nxt, reward, done


def main() -> int:
    rng = np.random.default_rng(42)
    q = np.zeros((N, N, len(ACTIONS)), dtype=np.float64)
    alpha, gamma = 0.25, 0.95
    episodes = 2200
    for ep in range(episodes):
        s = START
        epsilon = max(0.03, 0.8 * (1.0 - ep / episodes))
        for _ in range(40):
            if rng.random() < epsilon:
                a = int(rng.integers(len(ACTIONS)))
            else:
                a = int(np.argmax(q[s]))
            nxt, reward, done = step(s, a)
            target = reward if done else reward + gamma * np.max(q[nxt])
            q[s][a] += alpha * (target - q[s][a])
            s = nxt
            if done: break
    path, state = [START], START
    for _ in range(20):
        action = int(np.argmax(q[state]))
        state, _, done = step(state, action)
        path.append(state)
        if done: break
    print(f"greedy path: {path}")
    print(f"reached_goal: {state == GOAL}")
    assert state == GOAL and len(path) <= 10
    print("Assertions: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
