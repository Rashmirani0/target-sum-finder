import streamlit as st
from decimal import Decimal, InvalidOperation
from target_sum import find_combinations

st.set_page_config(page_title="Target Sum Finder", page_icon="🎯", layout="centered")

st.title("🎯 Target Sum Finder")
st.write("Easily find combinations of numbers from a list that add up to a precise target value.")

# Step 1: Input numbers
st.subheader("1. Enter your numbers")
numbers_input = st.text_area(
    "Paste a list of numbers (separated by spaces, commas, or new lines):",
    height=150,
    placeholder="Example:\n10, 3, 12, 343, 33, 32.92, 33.61, 4, 5.8, 4.6, 444.1, 900.4, 434, 45"
)

# Step 2: Target Sum
st.subheader("2. Enter the target sum")
target_input = st.text_input("Target number:", placeholder="Example: 906.2")

# Step 3: Advanced specific settings
with st.expander("Advanced Options"):
    max_combos = st.number_input("Maximum combinations to discover", min_value=1, max_value=10000, value=1000)

if st.button("Find Combinations", type="primary"):
    if not numbers_input.strip() or not target_input.strip():
        st.warning("Please enter both the list of numbers and the target completely.")
    else:
        try:
            # Replace commas and spaces with single spaces for consistent splitting
            clean_input = numbers_input.replace(',', ' ').replace('\n', ' ')
            numbers = [Decimal(x) for x in clean_input.split() if x.strip()]
            target = Decimal(target_input.strip())
            
            with st.spinner(f"Running highly optimized search on {len(numbers)} numbers..."):
                combinations = find_combinations(numbers, target, max_combinations=int(max_combos))
                
            if combinations:
                st.success(f"Discovered {len(combinations)} combination(s) that equal {target}!")
                
                # Display combinations nicely in the UI
                for i, combo in enumerate(combinations, 1):
                    combo_str = ", ".join(str(x) for x in combo)
                    st.code(f"Sum Subset {i}:\n[{combo_str}]")
                    
                if len(combinations) >= max_combos:
                    st.warning(f"Hit the maximum display limit of {max_combos} combinations! There are likely more.")
            else:
                st.error(f"No mathematically valid combinations found that add up to {target}.")
                
        except InvalidOperation:
            st.error("Invalid number detected. Ensure you only entered valid decimals or integers.")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")

st.markdown("---")
st.caption("🚀 Built with Python and Streamlit")
