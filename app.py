import streamlit as st
import pandas as pd

# --- STEP 1: DATA INGESTION ---
# @st.cache_data keeps the app fast by not re-reading the CSV on every click
@st.cache_data 
def load_data():
    # Ensure 'supply_chain_logs.csv' is in the same folder as this script
    df = pd.read_csv('supply_chain_logs.csv')
    return df

try:
    df = load_data()

    # Set up the page layout (Single-Screen Rule)
    st.set_page_config(page_title="Executive Supply Chain Pulse", layout="wide")
    st.title("🚢 Supply Chain Executive Cockpit")
    st.markdown("---")

    # --- STEP 2: KPI CALCULATION & VISUAL PARSIMONY ---
    # Calculate Benchmarks
    avg_target_days = df['Target_Delivery_Days'].mean()
    avg_actual_days = df['Actual_Delivery_Days'].mean()
    delivery_gap = avg_actual_days - avg_target_days

    avg_csat = df['CSAT_Score'].mean()
    target_csat = 4.5 # Defined benchmark
    
    total_revenue = df['Order_Value_PHP'].sum()

    # Build the UI Columns
    st.subheader("Core KPIs")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Avg. Delivery Time (Days)",
            value=round(avg_actual_days, 2),
            delta=round(delivery_gap, 2),
            delta_color="inverse" # Red if positive (late), Green if negative (early)
        )

    with col2:
        st.metric(
            label="Avg. Customer Satisfaction (CSAT)",
            value=round(avg_csat, 2),
            delta=round(avg_csat - target_csat, 2)
        )

    with col3:
        # Formatting revenue with Philippine Peso symbol and commas
        st.metric(label="Total Order Value (PHP)", value=f"₱ {total_revenue:,.2f}")

    st.markdown("---")

    # --- STEP 3 & 4: AI INSIGHT SIMULATION & ACTIONABILITY ---
    st.subheader("🧠 Algorithmic Insights")

    # Isolate Vendor B Data to detect anomalies
    vendor_b_data = df[df['Vendor'] == 'Vendor B']
    vendor_b_avg_days = vendor_b_data['Actual_Delivery_Days'].mean()

    # Threshold-based Logic
    if vendor_b_avg_days > 3.5:
        st.error(f"⚠️ **CRITICAL ALERT:** Supply chain latency detected. Primary bottleneck isolated to **Vendor B** with an average delivery time of {round(vendor_b_avg_days, 2)} days, severely missing targets. Risk to Q4 revenue is high.")
        
        # Triggered Workflow Buttons (Step 4)
        col_btn1, col_btn2 = st.columns([1, 3])
        with col_btn1:
            if st.button("📨 Escalate to Logistics Manager"):
                st.success("Action Executed: Automated workflow triggered. Memo sent to Logistics.")
        with col_btn2:
            if st.button("🛑 Pause Vendor B Contracts"):
                st.warning("Action Executed: Vendor B temporarily suspended in the ERP system.")
    else:
        st.success("✅ All vendor supply chains are operating within acceptable latency margins.")

except FileNotFoundError:
    st.error("Error: 'supply_chain_logs.csv' not found. Please ensure the file is in the correct directory.")