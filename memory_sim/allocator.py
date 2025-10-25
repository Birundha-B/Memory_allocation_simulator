from .block import Block

def first_fit(memory, size, pid):
    for b in memory.blocks:
        if b.free and b.size >= size:
            if b.size > size:
                # split
                leftover = Block(b.size - size)
                memory.blocks.insert(memory.blocks.index(b)+1, leftover)
                b.size = size
            b.free = False
            b.pid = pid
            return True
    return False

def best_fit(memory, size, pid):
    candidates = [b for b in memory.blocks if b.free and b.size >= size]
    if not candidates: return False
    best = min(candidates, key=lambda x: x.size)
    if best.size > size:
        leftover = Block(best.size - size)
        memory.blocks.insert(memory.blocks.index(best)+1, leftover)
        best.size = size
    best.free = False
    best.pid = pid
    return True

def worst_fit(memory, size, pid):
    candidates = [b for b in memory.blocks if b.free and b.size >= size]
    if not candidates: return False
    worst = max(candidates, key=lambda x: x.size)
    if worst.size > size:
        leftover = Block(worst.size - size)
        memory.blocks.insert(memory.blocks.index(worst)+1, leftover)
        worst.size = size
    worst.free = False
    worst.pid = pid
    return True

def next_fit(memory, size, pid, last_index=[0]):
    n = len(memory.blocks)
    for i in range(n):
        idx = (last_index[0] + i) % n
        b = memory.blocks[idx]
        if b.free and b.size >= size:
            if b.size > size:
                leftover = Block(b.size - size)
                memory.blocks.insert(idx+1, leftover)
                b.size = size
            b.free = False
            b.pid = pid
            last_index[0] = idx
            return True
    return False
