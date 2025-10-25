import random
import os
import pandas as pd
from .allocator import first_fit, best_fit, worst_fit, next_fit

def run_simulation(memory, strategy='first', steps=50, spawn_prob=0.5, min_size=10, max_size=100):
    history = []
    pid_counter = 1
    alloc_func = {
        'first': first_fit,
        'best': best_fit,
        'worst': worst_fit,
        'next': next_fit
    }[strategy]
    
    for t in range(steps):
        # Free random process
        occupied = [b for b in memory.blocks if not b.free]
        if occupied and random.random() < 0.3:
            b = random.choice(occupied)
            b.free = True
            b.pid = None
        
        # Allocate new process
        if random.random() < spawn_prob:
            size = random.randint(min_size, max_size)
            alloc_func(memory, size, pid_counter)
            pid_counter += 1
        
        # Record snapshot
        history.append({
            'time': t,
            'utilization': memory.utilization(),
            'ext_frag': memory.external_frag(),
            'internal_frag': memory.internal_frag(),
            'active_processes': len([b for b in memory.blocks if not b.free])
        })
    
    return history

def export_history_csv(history, path="data/history.csv"):
    # create folder if not exists
    folder = os.path.dirname(path)
    if folder and not os.path.exists(folder):
        os.makedirs(folder)
    df = pd.DataFrame(history)
    df.to_csv(path, index=False)
