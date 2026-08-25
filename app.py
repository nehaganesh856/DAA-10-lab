import streamlit as st
import random
import time
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Quick Sort Comparison",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Improving Quick Sort Efficiency")
st.subheader("Deterministic Quick Sort vs Randomized Quick Sort")

st.write(
    """
    This application compares **Deterministic Quick Sort (DQS)** and
    **Randomized Quick Sort (RQS)** for different types of input data.
    """
)

# -----------------------------
# Global comparison counter
# -----------------------------

comparisons = 0


# -----------------------------
# Partition
# -----------------------------

def partition(arr, low, high):
    global comparisons

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        comparisons += 1

        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# -----------------------------
# Deterministic Quick Sort
# -----------------------------

def deterministic_quicksort(arr, low, high):

    if low < high:

        pi = partition(arr, low, high)

        deterministic_quicksort(
            arr,
            low,
            pi - 1
        )

        deterministic_quicksort(
            arr,
            pi + 1,
            high
        )


# -----------------------------
# Randomized Quick Sort
# -----------------------------

def randomized_quicksort(arr, low, high):

    if low < high:

        # Select random pivot
        rand_idx = random.randint(low, high)

        # Move random pivot to the end
        arr[rand_idx], arr[high] = (
            arr[high],
            arr[rand_idx]
        )

        pi = partition(arr, low, high)

        randomized_quicksort(
            arr,
            low,
            pi - 1
        )

        randomized_quicksort(
            arr,
            pi + 1,
            high
        )


# -----------------------------
# Run Test
# -----------------------------

def run_test(sort_fn, arr):

    global comparisons

    # Copy original array
    a = arr[:]

    # Reset comparisons
    comparisons = 0

    # Start timer
    start = time.perf_counter()

    # Sort
    sort_fn(
        a,
        0,
        len(a) - 1
    )

    # End timer
    elapsed = (
        time.perf_counter() - start
    ) * 1000

    return comparisons, elapsed


# -----------------------------
# Generate Test Cases
# -----------------------------

def generate_test_cases(N):

    # Random input
    random_data = [
        random.randint(1, 100000)
        for _ in range(N)
    ]

    # Sorted input
    sorted_data = list(range(N))

    # Reverse sorted input
    reverse_data = list(
        range(N, 0, -1)
    )

    # Nearly sorted input
    nearly_sorted = list(range(N))

    # Slightly shuffle the array
    for _ in range(N // 20):

        i = random.randint(0, N - 1)
        j = random.randint(0, N - 1)

        nearly_sorted[i], nearly_sorted[j] = (
            nearly_sorted[j],
            nearly_sorted[i]
        )

    return {
        "Random": random_data,
        "Sorted": sorted_data,
        "Reverse": reverse_data,
        "Nearly Sorted": nearly_sorted
    }


# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.header("⚙️ Experiment Settings")

N = st.sidebar.slider(
    "Number of Elements",
    min_value=100,
    max_value=5000,
    value=1000,
    step=100
)

run_button = st.sidebar.button(
    "🚀 Run Experiment",
    use_container_width=True
)


# -----------------------------
# Run Experiment
# -----------------------------

if run_button:

    with st.spinner("Running Quick Sort experiments..."):

        test_cases = generate_test_cases(N)

        results = []

        for case, arr in test_cases.items():

            # Deterministic Quick Sort
            d_comps, d_time = run_test(
                deterministic_quicksort,
                arr
            )

            # Randomized Quick Sort
            r_comps, r_time = run_test(
                randomized_quicksort,
                arr
            )

            results.append({
                "Input Type": case,
                "DQS Comparisons": d_comps,
                "DQS Time (ms)": round(d_time, 2),
                "RQS Comparisons": r_comps,
                "RQS Time (ms)": round(r_time, 2)
            })

    df = pd.DataFrame(results)

    # -----------------------------
    # Results
    # -----------------------------

    st.success("Experiment completed successfully!")

    st.subheader("📊 Experimental Results")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------
    # Comparison Charts
    # -----------------------------

    st.subheader("📈 Comparisons")

    st.write("### Number of Comparisons")

    comparison_chart = df.set_index(
        "Input Type"
    )[[
        "DQS Comparisons",
        "RQS Comparisons"
    ]]

    st.bar_chart(comparison_chart)

    st.write("### Execution Time")

    time_chart = df.set_index(
        "Input Type"
    )[[
        "DQS Time (ms)",
        "RQS Time (ms)"
    ]]

    st.bar_chart(time_chart)

    # -----------------------------
    # Best Algorithm
    # -----------------------------

    st.subheader("🏆 Analysis")

    avg_dqs_comps = df[
        "DQS Comparisons"
    ].mean()

    avg_rqs_comps = df[
        "RQS Comparisons"
    ].mean()

    avg_dqs_time = df[
        "DQS Time (ms)"
    ].mean()

    avg_rqs_time = df[
        "RQS Time (ms)"
    ].mean()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Average DQS Comparisons",
            f"{avg_dqs_comps:,.0f}"
        )

        st.metric(
            "Average DQS Time",
            f"{avg_dqs_time:.2f} ms"
        )

    with col2:

        st.metric(
            "Average RQS Comparisons",
            f"{avg_rqs_comps:,.0f}"
        )

        st.metric(
            "Average RQS Time",
            f"{avg_rqs_time:.2f} ms"
        )

    # -----------------------------
    # Conclusion
    # -----------------------------

    if avg_rqs_time < avg_dqs_time:

        st.success(
            "Randomized Quick Sort performed faster on average "
            "for this experiment."
        )

    else:

        st.info(
            "Deterministic Quick Sort performed faster on average "
            "for this particular experiment."
        )

    st.markdown(
        """
        ### 📚 Complexity

        **Deterministic Quick Sort**
        - Best/Average Case: `O(n log n)`
        - Worst Case: `O(n²)`

        **Randomized Quick Sort**
        - Expected Case: `O(n log n)`
        - Worst Case: `O(n²)`

        Randomization reduces the probability of repeatedly choosing
        a poor pivot, especially for already sorted or unfavorable
        input arrangements.
        """
    )

else:

    st.info(
        "👈 Select the number of elements from the sidebar "
        "and click **Run Experiment** to start."
    )
