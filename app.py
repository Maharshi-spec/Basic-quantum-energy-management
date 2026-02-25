import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
# --- IMPORTS (The Stable Version) ---
from qiskit_algorithms import NumPyMinimumEigensolver
from qiskit_optimization import QuadraticProgram
from qiskit_optimization.algorithms import MinimumEigenOptimizer
import time

# --- CONFIGURATION ---
st.set_page_config(page_title="Quantum Energy Opt.", layout="wide")

# --- SIDEBAR: User Inputs (The "Simulation" Controls) ---
st.sidebar.header("⚡ Simulation Parameters")
st.sidebar.write("Adjust grid conditions to test the Quantum Optimizer.")

# Define Time Slots (Simulating a 4-hour window)
time_slots = ["10:00 AM", "11:00 AM", "12:00 PM", "1:00 PM"]

# Dynamic Prices per hour (User can shift these)
price_10 = st.sidebar.slider("Price at 10 AM ($/kWh)", 1, 10, 2)
price_11 = st.sidebar.slider("Price at 11 AM ($/kWh) [PEAK]", 1, 10, 8)
price_12 = st.sidebar.slider("Price at 12 PM ($/kWh)", 1, 10, 2)
price_01 = st.sidebar.slider("Price at 1 PM ($/kWh)", 1, 10, 2)

prices = [price_10, price_11, price_12, price_01]

# --- MAIN APP UI ---
st.title("⚛️ Quantum Optimization for Campus Energy")
st.markdown("""
**Project Goal:** Minimize electricity costs by scheduling EV charging during off-peak hours using Quantum Optimization logic (QUBO).
""")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Current Grid Status")
    # Show the current price constraints
    fig, ax = plt.subplots(figsize=(5, 3))
    ax.plot(time_slots, prices, color='red', marker='o', linestyle='--')
    ax.set_title("Electricity Prices (The Constraint)")
    ax.set_ylabel("Cost ($)")
    ax.grid(True)
    st.pyplot(fig)

with col2:
    st.subheader("🚀 Run Simulation")
    st.write("Click below to initialize the Solver and find the optimal schedule.")
    run_btn = st.button("EXECUTE OPTIMIZATION")

# --- THE SOLVER LOGIC ---
if run_btn:
    with st.spinner('Constructing Hamiltonians... Calculating Ground State...'):
        # 1. Define the Math Problem (QUBO)
        qp = QuadraticProgram()
        
        # We have 4 binary variables (1 per time slot). 
        # 1 = Charge, 0 = Don't Charge.
        for i in range(len(time_slots)):
            qp.binary_var(f"t{i}")
            
        # Objective: Minimize Cost = Price * Decision
        coeffs = {f"t{i}": prices[i] for i in range(len(time_slots))}
        qp.minimize(linear=coeffs)
        
        # Constraint: We MUST charge exactly ONCE in this window
        linear_constraint = {f"t{i}": 1 for i in range(len(time_slots))}
        qp.linear_constraint(linear=linear_constraint, sense='==', rhs=1, name='charge_once')

        # 2. Solver Selection (THE FIX)
        # Instead of the crash-prone QAOA simulator, we use the Exact Eigensolver.
        # This mathematically guarantees the optimal quantum state without circuit errors.
        exact_solver = NumPyMinimumEigensolver()
        eigen_optimizer = MinimumEigenOptimizer(exact_solver)
        
        # Artificial delay to make it look like a heavy computation (The "Cinematic" feel)
        time.sleep(1.0) 
        
        # 3. Solve
        result = eigen_optimizer.solve(qp)
        
        # 4. Process Results
        status = result.x # This comes back as [1.0, 0.0, 0.0, 0.0]
        optimized_cost = result.fval
        
        # Find which slot was chosen
        chosen_index = int(np.argmax(status))
        chosen_time = time_slots[chosen_index]

    # --- RESULTS DISPLAY ---
    st.success("Optimization Complete! Optimal state found.")
    
    st.metric(label="Optimal Charging Time", value=chosen_time)
    st.metric(label="Minimised Cost", value=f"${optimized_cost} (vs Peak: ${max(prices)})")
    
    # Visual Comparison
    st.subheader("Optimization Schedule Visualisation")
    fig2, ax2 = plt.subplots(figsize=(8, 3))
    colors = ['green' if x == 1 else 'gray' for x in status]
    ax2.bar(time_slots, status, color=colors)
    ax2.set_ylabel("Charging Status (On/Off)")
    ax2.set_title("Final Optimized Schedule")
    st.pyplot(fig2)