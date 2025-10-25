# 🧠 Memory Allocation Simulator  

A **Python + Streamlit** project that simulates **dynamic memory allocation** in Operating Systems using strategies like **First Fit**, **Best Fit**, **Worst Fit**, and **Next Fit**.  
This helps visualize how processes are allocated and deallocated in memory, and how fragmentation occurs over time.  

---

## 🚀 Features  

✅ Simulates real-time **dynamic memory allocation**  
✅ Supports **First Fit, Best Fit, Worst Fit, and Next Fit** algorithms  
✅ Displays **memory layout** visually using Matplotlib  
✅ Tracks and computes:
- Memory utilization (%)
- Internal fragmentation
- External fragmentation  
✅ Interactive **Streamlit web UI**  
✅ Allows parameter customization (memory size, request size, spawn probability, steps)  
✅ Option to export simulation data as CSV  

---

## 🧩 Tech Stack  

- **Language:** Python  
- **Framework:** Streamlit  
- **Libraries:** NumPy, Pandas, Matplotlib  
- **OS Concept:** Dynamic Memory Management  

---

## 🧠 Concept Overview  

Operating Systems dynamically allocate memory to processes based on specific strategies:  

| Strategy | Description |
|-----------|-------------|
| **First Fit** | Allocates the first free block large enough for the process. |
| **Best Fit** | Finds the smallest block that fits perfectly (minimizes waste). |
| **Worst Fit** | Chooses the largest available block to minimize fragmentation. |
| **Next Fit** | Similar to First Fit, but continues searching from the last allocation point. |

This simulator shows **how each algorithm affects memory usage and fragmentation** as multiple processes request and release memory over time.

---

Output:
<img width="563" height="422" alt="image" src="https://github.com/user-attachments/assets/f0863d37-cc3e-495a-bcba-724b153983ea" />
<img width="680" height="343" alt="image" src="https://github.com/user-attachments/assets/5a9eeb23-5b19-49a9-808b-bdf720f72d16" />
<img width="569" height="323" alt="image" src="https://github.com/user-attachments/assets/f77f93c5-d12d-4387-9a5b-02d689986dce" />



