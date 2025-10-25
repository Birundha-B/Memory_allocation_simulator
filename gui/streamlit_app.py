import streamlit as st
from memory_sim.memory import Memory
from memory_sim.engine import run_simulation, export_history_csv
from memory_sim.viz import draw_memory, plot_utilization, plot_fragmentation

st.title("Memory Allocation Simulator — Interactive")

total_memory = st.number_input("Total memory size", value=1000, min_value=10)
page_size = st.number_input("Page size (0 = off)", value=0, min_value=0)
strategy = st.selectbox("Strategy", ['first','best','worst','next'])
steps = st.number_input("Simulation steps", value=50, min_value=1)
spawn_prob = st.slider("Spawn probability", 0.0, 1.0, 0.5)
min_size = st.number_input("Min request size", value=20, min_value=1)
max_size = st.number_input("Max request size", value=150, min_value=min_size)

if st.button("Run Simulation"):
    mem = Memory(total_memory)
    history = run_simulation(mem, strategy=strategy, steps=steps,
                             spawn_prob=spawn_prob, min_size=min_size, max_size=max_size)
    
    st.subheader("Summary Metrics")
    st.write(f"Final utilization: {mem.utilization():.2f}%")
    st.write(f"Final external fragmentation: {mem.external_frag()}")
    st.write(f"Final internal fragmentation: {mem.internal_frag()}")
    st.write(f"Active processes (last tick): {len([b for b in mem.blocks if not b.free])}")
    
    st.subheader("Memory Layout")
    fig = draw_memory(mem)
    st.pyplot(fig)
    
    st.subheader("Fragmentation plots")
    fig1 = plot_utilization(history)
    st.pyplot(fig1)
    fig2 = plot_fragmentation(history)
    st.pyplot(fig2)
    
    # export
    export_history_csv(history, "data/streamlit_last.csv")
    st.success("Simulation data exported to data/streamlit_last.csv")
