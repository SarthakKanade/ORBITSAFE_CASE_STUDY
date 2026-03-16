import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# SETTINGS
sns.set_theme(style="darkgrid")
plt.rcParams['figure.facecolor'] = '#f0f2f6'
plt.rcParams['font.sans-serif'] = ['Arial', 'sans-serif'] # Common fallback

def show_dashboard():
    # 1. LOAD DATA
    try:
        catalog = pd.read_csv('orbitsafe_catalog.csv')
        monitoring = pd.read_csv('orbitsafe_monitoring.csv')
        business = pd.read_csv('orbitsafe_business.csv')
    except Exception as e:
        print(f"❌ ERROR: Data files not found. Please run 'python3 generate_data.py' first.")
        return

    print("📊 Generating Enhanced Master Dashboard... (Optimizing Layout)")

    # 2. CREATE DASHBOARD (3x2 Grid)
    fig, axes = plt.subplots(3, 2, figsize=(16, 12))
    fig.suptitle('ORBITSAFE: MASTER INTELLIGENCE DASHBOARD', fontsize=22, fontweight='bold', color='#1a5276', y=0.98)

    # --- ROW 1: CATALOG ANALYTICS ---
    # G1: Catalog Composition
    sns.countplot(data=catalog, x='Object_Type', hue='Object_Type', palette='viridis', ax=axes[0, 0], legend=False)
    axes[0, 0].set_title('Tracked Debris Composition', fontsize=12, fontweight='bold', pad=10)
    axes[0, 0].tick_params(axis='x', rotation=15, labelsize=9)
    
    # G2: Altitude Clusters
    sns.histplot(data=catalog, x='Orbit_Altitude_km', bins=15, color='#2874a6', kde=True, ax=axes[0, 1])
    axes[0, 1].set_title('Debris Density by Altitude (km)', fontsize=12, fontweight='bold', pad=10)
    axes[0, 1].tick_params(labelsize=9)

    # --- ROW 2: RISK MONITORING ---
    # G3: Alert Status
    status_counts = monitoring['Status'].value_counts()
    sns.barplot(x=status_counts.index, y=status_counts.values, hue=status_counts.index, palette='magma', ax=axes[1, 0], legend=False)
    axes[1, 0].set_title('Operational Alert Distribution', fontsize=12, fontweight='bold', pad=10)
    axes[1, 0].set_ylabel('Count', fontsize=10)
    axes[1, 0].tick_params(axis='x', rotation=10, labelsize=9)

    # G4: Risk Heatmap
    sns.scatterplot(data=monitoring, x='Miss_Distance_m', y='Collision_Probability', 
                    hue='Status', s=80, palette='Set1', ax=axes[1, 1])
    axes[1, 1].set_yscale('log')
    axes[1, 1].set_title('Collision Probability vs Separation', fontsize=12, fontweight='bold', pad=10)
    axes[1, 1].tick_params(labelsize=9)
    axes[1, 1].legend(fontsize=8, loc='upper right')

    # --- ROW 3: BUSINESS ROI ---
    # G5: Financial Scaling
    sns.lineplot(data=business, x='Month', y='Monthly_Revenue_Cr', marker='o', 
                 color='#1e8449', linewidth=2.5, ax=axes[2, 0])
    axes[2, 0].set_title('Revenue Growth (Cr)', fontsize=12, fontweight='bold', pad=10)
    axes[2, 0].fill_between(business['Month'], business['Monthly_Revenue_Cr'], color='#abebc6', alpha=0.3)
    axes[2, 0].tick_params(labelsize=9)

    # G6: Asset Protection ROI
    sns.barplot(data=business, x='Month', y='Maneuvers_Saved', hue='Month', palette='flare', ax=axes[2, 1], legend=False)
    axes[2, 1].set_title('High-Risk Maneuvers Avoided', fontsize=12, fontweight='bold', pad=10)
    axes[2, 1].tick_params(labelsize=9)

    # --- ADVANCED LAYOUT TUNING ---
    # Increase space between subplots specifically to prevent overlap
    plt.tight_layout(pad=4.0, h_pad=3.0, w_pad=2.0, rect=[0, 0, 1, 0.96])
    
    print("✅ Layout Optimized. Close the window to exit.")
    plt.show()

if __name__ == "__main__":
    show_dashboard()
