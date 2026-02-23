# Streamlit UI (Main Dashboard)
# app.py

import streamlit as st
import pandas as pd
import time
import plotly.graph_objects as go
import plotly.express as px

from core.disk_engine import create_disk_blocks
from core.scheduler import fcfs_schedule
from core.optimizer import optimized_scan
from core.fraud_detector import detect_fraud
from core.performance import calculate_metrics

st.set_page_config(page_title="Fraud Burst Detection System", layout="wide", page_icon="🛡️")

# Custom CSS for a Premium Look
st.markdown("""
<style>
/* App background */
.stApp {
    background-color: #000000;
}
/* Title & Text styling */
h1, h2, h3, h4, h5, h6 {
    color: #f8fafc !important;
}
h1 {
    font-weight: 800;
}
p, li, label {
    color: #cbd5e1 !important;
}
/* Metrics Card Styling */
div[data-testid="metric-container"] {
    background-color: #121212;
    border-radius: 12px;
    padding: 24px;
    box-shadow: 0 4px 10px rgba(255,255,255,0.02);
    border: 1px solid #333333;
    transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
}
div[data-testid="metric-container"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 20px rgba(255,255,255,0.05);
}
div[data-testid="stMetricValue"] > div {
    font-size: 2rem !important;
    font-weight: 700 !important;
    color: #60a5fa !important;
}
div[data-testid="stMetricLabel"] > label {
    font-size: 1rem !important;
    font-weight: 600 !important;
    color: #94a3b8 !important;
}

/* Sidebar styling */
section[data-testid="stSidebar"] {
    background-color: #0f172a;
    border-right: 1px solid #1e293b;
}
/* Button Styling */
div.stButton > button:first-child {
    background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
    color: white;
    font-weight: bold;
    border: none;
    border-radius: 8px;
    padding: 0.6rem;
    transition: all 0.3s;
}
div.stButton > button:first-child:hover {
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
    transform: translateY(-2px);
}
div.stButton > button:last-child {
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Banner & Header ---------------- #
col_img, col_title = st.columns([1, 10])
with col_img:
    st.image("https://cdn-icons-png.flaticon.com/512/5551/5551980.png", width=65) # Cool shield/bank icon
with col_title:
    st.title("Financial Fraud Burst Detection")
st.markdown("<p style='font-size: 1.1rem; margin-top: -10px; margin-bottom: 20px;'>Advanced system combining disk scheduling simulation with real-time fraud burst analysis.</p>", unsafe_allow_html=True)


# ---------------- Sidebar ---------------- #
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3233/3233508.png", width=70)
    st.markdown("### ⚙️ Engine Settings")
    st.divider()
    
    uploaded_file = st.file_uploader("Upload Transaction CSV", type=["csv"], help="Upload the dataset containing transaction details.")
    
    st.markdown("#### System Configuration")
    block_size = st.slider("Disk Block Size", 5, 50, 100, help="Number of records per simulated disk block.")
    
    algorithm = st.selectbox(
        "Scheduling Algorithm",
        ["Optimized", "FCFS", "None"],
        help="Algorithm used for disk scan simulation."
    )
    
    st.divider()
    run_button = st.button("🚀 Run Analysis", use_container_width=True)
    clear_button = st.button("🗑️ Clear Data", use_container_width=True)

if clear_button:
    st.rerun()

# ---------------- Main Logic ---------------- #
if uploaded_file and run_button:
    with st.spinner("Processing data & detecting anomalies... ⏳"):
        df = pd.read_csv(uploaded_file)
        
        # Disk Blocks
        blocks = create_disk_blocks(df, block_size)
    
        # Scheduling
        start_time = time.time()
        if algorithm == "FCFS":
            schedule_result = fcfs_schedule(blocks)
        elif algorithm == "Optimized":
            schedule_result = optimized_scan(blocks)
        else:
            schedule_result = {"access_order": range(len(blocks)), "seek_distance": 0}
        end_time = time.time()
    
        # Fraud Detection
        fraud_accounts = detect_fraud(df)
    
        # Metrics
        metrics = calculate_metrics(blocks, schedule_result, start_time, end_time)
        time.sleep(0.5) # Simulate slight processing for UI effect
        
    st.success("✅ Analysis Complete!")

    # ---------------- Create Tabs for Organization ---------------- #
    tab1, tab2, tab3 = st.tabs(["📊 Executive Dashboard", "� Fraud Insights", "⚙️ System Performance"])

    with tab1:
        st.markdown("### System Overview")
        # KPI Cards
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        kpi1.metric("Total Transactions", f"{len(df):,}")
        kpi2.metric("Unique Accounts", f"{df['account_id'].nunique()}")
        kpi3.metric("Blocks Scanned", f"{metrics['blocks_scanned']:,}")
        
        fraud_count = len(fraud_accounts)
        kpi4.metric("Threats Detected", f"{fraud_count}", delta=f"{fraud_count} Fraud Bursts" if fraud_count > 0 else "Secure", delta_color="inverse")

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📄 Transaction Preview")
        
        # Display DataFrame nicely
        def highlight_fraud(row):
            if row['account_id'] in fraud_accounts:
                return ['background-color: #7f1d1d; color: white'] * len(row)
            return [''] * len(row)
            
        styled_df = df.head(15).style.apply(highlight_fraud, axis=1)
        st.dataframe(styled_df, use_container_width=True)


    with tab2:
        st.markdown("### 🚨 Fraud Analysis")
        if fraud_accounts:
            st.error(f"**Attention!** Fraud Burst Detected in {len(fraud_accounts)} Account(s): **{', '.join(fraud_accounts)}**")
            
            # Visualize the fraud
            st.markdown("#### Transaction Timeline")
            # Convert timestamp for zooming
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            
            # Create interactive scatter plot to show transaction bursts
            df['is_fraud'] = df['account_id'].apply(lambda x: "Fraud Burst" if x in fraud_accounts else "Normal")
            fig_scatter = px.scatter(
                df, x="timestamp", y="amount", 
                color="is_fraud",
                color_discrete_map={"Normal": "#94a3b8", "Fraud Burst": "#ef4444"},
                hover_data=["account_id", "location", "transaction_id"],
                title="Transaction Amounts Over Time"
            )
            fig_scatter.update_traces(marker=dict(size=8, opacity=0.8, line=dict(width=1, color='DarkSlateGrey')))
            fig_scatter.update_layout(
                plot_bgcolor="#000000",
                paper_bgcolor="#000000",
                font_color="#f8fafc",
                xaxis_title="Time",
                yaxis_title="Transaction Amount ($)",
                legend_title="Transaction Type",
                hovermode="x unified"
            )
            st.plotly_chart(fig_scatter, use_container_width=True)

            # Details
            st.markdown("#### Suspect Transactions List")
            fraud_df = df[df['account_id'].isin(fraud_accounts)].sort_values(by="amount", ascending=False)
            st.dataframe(fraud_df, use_container_width=True)
        else:
            st.success("No Fraud Burst Detected across the dataset.")
            st.info("The system monitored all accounts. No rapid succession of high-value transactions met the fraud criteria.")


    with tab3:
        st.markdown("### ⚙️ Disk Scheduling Performance")
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.metric("Total Seek Distance", f"{metrics['seek_distance']:,}")
            st.metric("Execution Time", f"{metrics['execution_time']*1000:.2f} ms")
            st.metric("Algorithm Used", algorithm)
            
            st.info(f"The **{algorithm}** algorithm was utilized to simulate disk reads across **{metrics['blocks_scanned']}** data blocks.")
        
        with col2:
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=[algorithm],
                y=[metrics["seek_distance"]],
                marker_color='#3b82f6',
                width=0.4,
                text=[f"{metrics['seek_distance']:,}"],
                textposition='auto'
            ))
            fig.update_layout(
                title="Seek Distance Performance",
                xaxis_title="Algorithm",
                yaxis_title="Total Distance Units",
                plot_bgcolor="#000000",
                paper_bgcolor="#000000",
                font_color="#f8fafc",
                height=350,
                margin=dict(l=40, r=40, t=60, b=40)
            )
            # Add subtle grid
            fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#333333')
            st.plotly_chart(fig, use_container_width=True)

elif not uploaded_file:
    # Empty State Configuration
    st.markdown("<br><br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        st.markdown("""
        <div style='text-align: center; padding: 40px; background-color: #121212; border-radius: 12px; box-shadow: 0 4px 10px rgba(255,255,255,0.05); border: 1px dashed #333333;'>
            <h2 style='color: #94a3b8; font-size: 3rem; margin-bottom: 0;'>📥</h2>
            <h3 style='color: #f8fafc;'>Awaiting Data</h3>
            <p style='color: #cbd5e1; font-size: 1.1rem;'>Please upload a transaction CSV from the sidebar and click <b>Run Analysis</b> to begin.</p>
        </div>
        """, unsafe_allow_html=True)
