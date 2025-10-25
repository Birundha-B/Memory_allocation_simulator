# simulator.py
import argparse
from memory_sim.engine import run_simulation, export_history_csv
from memory_sim.viz import plot_utilization, draw_memory, plot_fragmentation

def main():
    parser = argparse.ArgumentParser(description="Memory Allocation Simulator - CLI")
    parser.add_argument("--mem", type=int, default=1000, help="Total memory size")
    parser.add_argument("--strategy", choices=["first","best","worst","next"], default="best")
    parser.add_argument("--steps", type=int, default=300)
    parser.add_argument("--page", type=int, default=None, help="Page size (optional)")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--spawn", type=float, default=0.6)
    args = parser.parse_args()

    strategies = ["first","best","worst","next"]
    histories = {}
    for s in strategies:
        h, mem, alloc = run_simulation(total_memory=args.mem, strategy=s, steps=args.steps,
                                       spawn_prob=args.spawn, min_req=20, max_req=150,
                                       page_size=args.page, seed=args.seed, verbose=False)
        print(f"Strategy={s} final utilization={h[-1]['utilization']:.3f} ext_frag={h[-1]['external_fragmentation']}")
        histories[s] = h

    plot_utilization(histories, title="Utilization across strategies")
    # show final layout for one strategy
    h, mem, alloc = run_simulation(total_memory=args.mem, strategy=args.strategy, steps=args.steps,
                                   spawn_prob=args.spawn, min_req=20, max_req=150,
                                   page_size=args.page, seed=args.seed, verbose=False)
    draw_memory(mem)
    plot_fragmentation(h, title=f"Fragmentation ({args.strategy})")
    # export CSV
    export_history_csv(h, "data/simulation_last.csv")
    print("Saved last run history to data/simulation_last.csv")

if __name__ == "__main__":
    main()
