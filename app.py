import io
import contextlib
import streamlit as st

from nt_core import run_core
from nt_combi import run_combi
from nt_omni import run_omni

# Page Configuration
st.set_page_config(page_title="Euclidean Calculator", page_icon="💯", layout="centered")

st.title("Euclidean Calculator")
st.write("Select a model, choose your calculation type, and derive step-by-step solutions.")

st.divider()

# 1. Model Selection
st.subheader("1. Select Model")
model_choice = st.segmented_control(
    "Choose evaluation depth:",
    options=["Core", "Combi", "Omni"],
    default="Omni",
    selection_mode="single"
)

# Model Descriptions Mapping
model_descriptions = {
    "Core": "**Core**: Computes raw Greatest Common Divisor (GCD) and Least Common Multiple (LCM) using Python's C-optimized math engine.",
    "Combi": "**Combi**: Calculates GCD, LCM, Linear Combination, and SymPy-backed Diophantine solutions.",
    "Omni": "**Omni**: Provides full chain-of-thought derivation, step-by-step Euclidean division tables, and line-by-line backward substitution proofs (including full 6-step Diophantine solutions)."
}

if model_choice in model_descriptions:
    st.info(model_descriptions[model_choice])
else:
    st.warning("Please select a model above.")

st.divider()

# 2. Problem Type Selection (Standard vs. Diophantine)
st.subheader("2. Select Problem Type")
problem_type = st.radio(
    "Choose what you want to solve:",
    ["Standard GCD / LCM / Linear Combination", "Linear Diophantine Equation (ax + by = c)"],
    horizontal=True
)

# 3. Dynamic Input Slots based on Problem Type
user_input = ""
diophantine_inputs = None

if problem_type == "Standard GCD / LCM / Linear Combination":
    st.subheader("Input Numbers")
    user_input = st.text_input(
        "Enter space-separated integers (e.g., 1680 810):",
        value="",
        placeholder="ex. 1680 810"
    )
else:
    st.subheader("Input Diophantine Coefficients ($ax + by = c$)")
    col1, col2, col3 = st.columns(3)
    with col1:
        a_val = st.text_input("Coefficient a", value="15")
    with col2:
        b_val = st.text_input("Coefficient b", value="10")
    with col3:
        c_val = st.text_input("Constant c", value="100")
    
    # Combine into space-separated format for the modules
    user_input = f"{a_val} {b_val} {c_val}"

# 4. Calculate button & Output Display
st.divider()

if st.button("Calculate", type="primary", use_container_width=True):
    if not user_input.strip():
        st.error("Input cannot be empty. Please enter valid numbers.")
    elif not model_choice:
        st.error("Please select a model before calculating.")
    else:
        try:
            # Parse inputs into a list of integers
            numbers = [int(n.strip()) for n in user_input.split()]
            
            if problem_type == "Standard GCD / LCM / Linear Combination" and len(numbers) < 2:
                st.error("Please enter at least two space-separated integers.")
            elif problem_type == "Linear Diophantine Equation (ax + by = c)" and len(numbers) != 3:
                st.error("Please provide valid integer values for a, b, and c.")
            else:
                # Capture print statements from calculator modules
                output_buffer = io.StringIO()
                with contextlib.redirect_stdout(output_buffer):
                    if model_choice == "Core":
                        run_core(numbers)
                    elif model_choice == "Combi":
                        run_combi(numbers)
                    elif model_choice == "Omni":
                        run_omni(numbers)
                
                result = output_buffer.getvalue()

                # Output displayed cleanly below
                st.subheader("Output Result")
                st.code(result, language="text")

        except ValueError:
            st.error("Invalid input! Please enter valid integers only.")