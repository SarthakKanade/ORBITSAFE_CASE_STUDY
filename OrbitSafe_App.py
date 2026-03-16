import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="OrbitSafe Intelligence Hub",
    page_icon="🛰️",
    layout="wide",
)

# --- DATA LOADING ---
@st.cache_data
def load_data():
    catalog_df = pd.read_csv('orbitsafe_catalog.csv')
    monitoring_df = pd.read_csv('orbitsafe_monitoring.csv')
    business_df = pd.read_csv('orbitsafe_business.csv')
    return catalog_df, monitoring_df, business_df

try:
    df_catalog, df_monitoring, df_business = load_data()
except FileNotFoundError:
    st.error("Data files not found. Please run `generate_data.py` first.")
    st.stop()

# --- SIDEBAR ---
st.sidebar.title("OrbitSafe Operations")
st.sidebar.image("https://img.icons8.com/color/96/000000/space-shuttle.png", width=100)
selection = st.sidebar.radio("Navigation", ["Executive Overview", "Debris Catalog Analysis", "Collision Risk Monitoring", "Business ROI Dashboard"])

st.sidebar.markdown("---")
st.sidebar.info(
    "**OrbitSafe v1.0**\n\n"
    "Securing Low Earth Orbit for a Sustainable Space Future."
)

# --- APP PAGES ---

if selection == "Executive Overview":
    st.title("🛰️ OrbitSafe: Executive Intelligence Hub")
    st.markdown("Monitor real-time space debris threats and operational cost savings.")
    
    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Cataloged Objects", f"{len(df_catalog)}")
    with col2:
        st.metric("Monitored Events", f"{len(df_monitoring)}")
    with col3:
        critical_events = len(df_monitoring[df_monitoring['Status'].str.contains('CRITICAL', na=False)])
        st.metric("Critical Alerts", f"{critical_events}", delta_color="inverse", delta=f"{critical_events} Pending")
    with col4:
        total_rev = df_business['Monthly_Revenue_Cr'].sum()
        st.metric("Total Revenue (₹ Cr)", f"{total_rev:.2f} Cr")

    st.subheader("Current Space Risk Map")
    fig_overview = px.scatter(
        df_catalog, 
        x="Orbit_Altitude_km", 
        y="Size_m", 
        color="Object_Type",
        hover_data=["Object_ID"],
        title="Orbital Environment Snapshot",
        template="plotly_dark"
    )
    st.plotly_chart(fig_overview, use_container_width=True)

elif selection == "Debris Catalog Analysis":
    st.title("📊 Debris Catalog Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Tracked Object Composition")
        fig_type = px.pie(df_catalog, names='Object_Type', hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig_type, use_container_width=True)
        
    with col2:
        st.subheader("Altitude Distribution")
        fig_alt = px.histogram(df_catalog, x="Orbit_Altitude_km", nbins=20, color="Object_Type", barmode="overlay")
        st.plotly_chart(fig_alt, use_container_width=True)

    st.subheader("Catalog Explorer")
    st.dataframe(df_catalog, use_container_width=True)

elif selection == "Collision Risk Monitoring":
    st.title("⚠️ Collision Risk Monitoring")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Alert Status Distribution")
        status_counts = df_monitoring['Status'].value_counts().reset_index()
        fig_status = px.bar(status_counts, x='Status', y='count', color='Status')
        st.plotly_chart(fig_status, use_container_width=True)
        
    with col2:
        st.subheader("Probability vs Separation")
        fig_risk = px.scatter(df_monitoring, x="Miss_Distance_m", y="Collision_Probability", 
                              color="Status", size="Relative_Velocity_km_s",
                              log_y=True, hover_data=["Primary_Asset", "Threat_Object"])
        st.plotly_chart(fig_risk, use_container_width=True)

    st.subheader("Live Event Log")
    st.dataframe(df_monitoring.sort_values(by="Timestamp", ascending=False), use_container_width=True)

elif selection == "Business ROI Dashboard":
    st.title("💰 Business Intelligence & ROI")
    
    st.subheader("Monthly Revenue Trends")
    fig_savings = px.area(df_business, x="Month", y="Monthly_Revenue_Cr", 
                          title="Revenue Growth (OrbitSafe Business Model)")
    st.plotly_chart(fig_savings, use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Maneuvers Avoided by Type")
        fig_maneuvers = px.bar(df_business, x="Month", y="Maneuvers_Saved", color_discrete_sequence=['#2ecc71'])
        st.plotly_chart(fig_maneuvers, use_container_width=True)
    with col2:
        st.subheader("Customer Growth")
        fig_customers = px.line(df_business, x="Month", y="Active_Clients", markers=True)
        st.plotly_chart(fig_customers, use_container_width=True)

# --- FOOTER ---
st.markdown("---")
st.caption("Developed by Sarthak Kanade for OrbitSafe | Data generated via specialized OrbitSafe-v1 logic.")
