import ctypes
import os
import random

dll_path = os.path.abspath("cube_sim.dll")
cube_lib = ctypes.CDLL(dll_path)

cube_lib.resetCube.restype = None
cube_lib.applyMove.argtypes = [ctypes.c_int]
cube_lib.isSolved.restype = ctypes.c_int
cube_lib.getCube.argtypes = [ctypes.c_int, ctypes.c_int]
cube_lib.getCube.restype = ctypes.c_int

class CubeEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        cube_lib.resetCube()
        return self.get_state()

    def step(self, action):
        cube_lib.applyMove(action)
        state = self.get_state()
        done = bool(cube_lib.isSolved())
        reward = 10.0 if done else -0.01  # +10, -0.01
        return state, reward, done

    def get_state(self):
        state = []
        for f in range(6):
            for i in range(9):
                state.append(cube_lib.getCube(f, i))
        return state


env = CubeEnv()
# print("Initial State:", env.get_state())
# new_state, reward, done = env.step(0)

max_scramble_depth = 30
target_accuracy = 0.95   

for N in range(1, max_scramble_depth + 1):
    print(f"--- LEVEL {N}: Scrambling {N} times ---")
    
    success_count = 0
    total_games_at_this_level = 100 
    
    while True:
        
        for game in range(total_games_at_this_level):
            env.reset()
            last_action = None
            for _ in range(N):
                while True:
                    random_move = random.randint(0, 11)
                    if random_move != last_action:
                        last_action = random_move
                        break
                env.step(random_move)
            state = env.get_current_state()
            
            for move_count in range(N * 2):
                action = brain.predict(state)
                
                next_state, reward, is_done = env.step(action)
                
                memory.save(state, action, reward, next_state, is_done)
                
                state = next_state
                
                if is_done:
                    success_count += 1
                    break

            brain.train_on_past_memories()

        accuracy = success_count / total_games_at_this_level
        print(f"Accuracy at level {N}: {accuracy*100}%")
        
        if accuracy >= target_accuracy:
            print(f"Mastered Level {N}! Moving to {N+1}...")
            break
        else:
            success_count = 0