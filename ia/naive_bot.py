import sys
import os
import statistics

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'game'))

from game_engine import FlappyBirdEnv

def naive_action(state):
    velocity = state[1]
    bird_above_gap_top = state[3]
    bird_bas_gap_bas = state[4]
    if bird_above_gap_top > bird_bas_gap_bas and velocity > -0.3:
        return 1

def run(n_games=50):
    env = FlappyBirdEnv()
    scores = []

    for i in range(n_games):
        state = env.reset()
        done = False
        while not done:
            action = naive_action(state)
            state, reward, done = env.step(action)
        scores.append(env.score)
        print(f"Partie {i + 1} : score = {env.score}")

    print(f"\nScore moyen sur {n_games} parties : {sum(scores) / len(scores):.1f}")

if __name__ == '__main__':
    run()