import matplotlib.pyplot as plt

def draw_memory(memory, figsize=(10,1.5)):
    fig, ax = plt.subplots(figsize=figsize)
    left = 0
    for b in memory.blocks:
        color = 'lightgray' if b.free else 'tab:blue'
        ax.barh(0, b.size, left=left, height=0.5, color=color, edgecolor='k')
        label = "FREE" if b.free else f"PID{b.pid}"
        if b.size > max(6, memory.total_size*0.02):
            ax.text(left + b.size/2, 0, label, ha='center', va='center',
                    fontsize=8, color='white' if not b.free else 'black')
        left += b.size
    ax.set_xlim(0, memory.total_size)
    ax.set_yticks([])
    ax.set_title("Memory Layout")
    return fig

def plot_utilization(history):
    fig, ax = plt.subplots()
    ax.plot([h['time'] for h in history], [h['utilization'] for h in history])
    ax.set_xlabel("Time")
    ax.set_ylabel("Memory Utilization (%)")
    ax.set_title("Memory Utilization Over Time")
    return fig

def plot_fragmentation(history):
    fig, ax = plt.subplots()
    ax.plot([h['time'] for h in history], [h['ext_frag'] for h in history], label="External")
    ax.plot([h['time'] for h in history], [h['internal_frag'] for h in history], label="Internal")
    ax.set_xlabel("Time")
    ax.set_ylabel("Fragmentation")
    ax.set_title("Fragmentation Over Time")
    ax.legend()
    return fig
