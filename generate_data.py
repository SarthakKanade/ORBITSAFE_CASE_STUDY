"""
================================================================================
ORBITSAFE SPACE TECHNOLOGIES - DATA GENERATOR (PROFESSIONAL VERSION)
Logic: Generates 3 datasets for specialized orbit analytics.
================================================================================
"""

import pandas as pd
import numpy as np
import uuid, random
from datetime import datetime, timedelta

# Set seeds for university-standard repeatability
np.random.seed(42)
random.seed(42)

# Constants
NUM_OBJECTS = 300
NUM_EVENTS = 500
NUM_CLIENTS = 25
ALTITUDES = [400, 550, 600, 800, 1200]
START_DATE = datetime(2025, 1, 1)

def random_timestamp(start: datetime, days: int = 365) -> datetime:
    return start + timedelta(
        days=random.randint(0, days),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )

print("Generating Orbit Debris Catalog Dataset...")
catalog = []
object_types = ['Active Satellite', 'Rocket Body', 'Small Debris', 'Tool/Fragment']
probs = [0.25, 0.15, 0.50, 0.10]

for i in range(NUM_OBJECTS):
    obj_id = f'RSO-{10000 + i}'
    obj_type = np.random.choice(object_types, p=probs)
    # Log-normal distribution for size (most debris is small)
    size_m = round(float(np.random.lognormal(-1, 0.5)), 3)
    altitude = random.choice(ALTITUDES)
    velocity = round(float(np.random.normal(7.5, 0.2)), 2)
    
    catalog.append({
        'Object_ID': obj_id,
        'Object_Type': obj_type,
        'Size_m': size_m,
        'Orbit_Altitude_km': altitude,
        'Velocity_km_s': velocity,
        'Last_Observed': random_timestamp(START_DATE).strftime('%Y-%m-%d %H:%M')
    })

df_catalog = pd.DataFrame(catalog)
print(f"   Done - {len(df_catalog)} objects cataloged.")


print("Generating Collision Monitoring Dataset...")
monitoring = []
# We'll pick primary assets and threat objects from the catalog
primaries = df_catalog[df_catalog['Object_Type'] == 'Active Satellite']

for i in range(NUM_EVENTS):
    primary = primaries.sample(1).iloc[0]
    threat = df_catalog[df_catalog['Object_ID'] != primary['Object_ID']].sample(1).iloc[0]
    
    # Miss distance follows exponential (most are safe misses)
    miss_dist = round(float(np.random.exponential(1200)), 1)
    # Simple risk score logic
    rel_speed = round(float(np.random.normal(10.0, 2.5)), 2)
    
    # Collision Probability calculation (simplified)
    score = (rel_speed**2 * 100) / (miss_dist + 1)
    prob = 1 / (1 + np.exp(10 - score/500))
    
    status = 'HIGH_ALERT' if prob > 0.001 else 'MONITORING'
    if miss_dist < 50 and prob > 0.01:
        status = 'CRITICAL_CONJUNCTION'

    monitoring.append({
        'Event_ID': str(uuid.uuid4())[:8].upper(),
        'Primary_Asset': primary['Object_ID'],
        'Threat_Object': threat['Object_ID'],
        'Miss_Distance_m': miss_dist,
        'Relative_Velocity_km_s': rel_speed,
        'Collision_Probability': round(float(prob), 6),
        'Status': status,
        'Timestamp': random_timestamp(START_DATE).strftime('%Y-%m-%d %H:%M')
    })

df_monitoring = pd.DataFrame(monitoring)
print(f"   Done - {len(df_monitoring)} conjunction events logged.")


print("Generating Business & Financial Metrics Dataset...")
# We show the 12-month ramp-up to 25 clients
business = []
base_fee = 5.0 # Crores
operating_cost = 1.0 # Crore per month

for month in range(1, 13):
    # Growth ramp up
    clients = int(np.clip(month * 2 + 1, 0, 25))
    if month == 12: clients = 25
    
    monthly_rev = round(clients * (base_fee / 12), 2)
    alerts = int(clients * 8 + np.random.randint(-5, 15))
    savings = int(alerts * 0.15 + np.random.randint(0, 3))
    
    business.append({
        'Month': month,
        'Active_Clients': clients,
        'Monthly_Revenue_Cr': monthly_rev,
        'Operating_Cost_Cr': operating_cost,
        'Alerts_Handled': alerts,
        'Maneuvers_Saved': savings,
        'Customer_Satisfaction': round(float(np.random.normal(8.5, 0.4)), 1)
    })

df_business = pd.DataFrame(business)
print(f"   Done - 12 months of financial data created.")

# Saving files
df_catalog.to_csv('orbitsafe_catalog.csv', index=False)
df_monitoring.to_csv('orbitsafe_monitoring.csv', index=False)
df_business.to_csv('orbitsafe_business.csv', index=False)

print("\n[SUCCESS] All 3 OrbitSafe CSV files saved successfully!")
