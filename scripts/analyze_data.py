"""
Analyze NYC collision data from Oracle Autonomous Database.
"""

import oracledb
import pandas as pd
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Connect to database
print("Connecting to database...")
connection = oracledb.connect(
    user=os.getenv('DB_USERNAME'),
    password=os.getenv('DB_PASSWORD'),
    dsn=os.getenv('DB_DSN'),
    config_dir=os.getenv('WALLET_LOCATION'),
    wallet_location=os.getenv('WALLET_LOCATION'),
    wallet_password=os.getenv('WALLET_PASSWORD')
)
print("✓ Connected\n")

print("=" * 70)
print(" " * 20 + "NYC COLLISION ANALYSIS")
print("=" * 70)

# Query 1: Top vehicle types
print("\n📊 TOP 10 VEHICLE TYPES IN COLLISIONS")
print("-" * 70)

df = pd.read_sql("""
    select 
        vehicle_type,
        count(*) as collision_count,
        round(count(*) * 100.0 / sum(count(*)) over (), 1) as percentage
    from nyc_collisions
    where vehicle_type is not null
    group by vehicle_type
    order by collision_count desc
    fetch first 10 rows only
""", connection)

for idx, row in df.iterrows():
    print(f"{idx+1:2}. {row['VEHICLE_TYPE']:<35} {row['COLLISION_COUNT']:>6,} ({row['PERCENTAGE']:>4}%)")

# Query 2: Time of day patterns
print("\n🕐 COLLISIONS BY TIME OF DAY")
print("-" * 70)

df = pd.read_sql("""
    select 
        case 
            when substr(crash_time, 1, 2) between '06' and '11' then 'Morning (6am-11am)'
            when substr(crash_time, 1, 2) between '12' and '17' then 'Afternoon (12pm-5pm)'
            when substr(crash_time, 1, 2) between '18' and '21' then 'Evening (6pm-9pm)'
            else 'Night (10pm-5am)'
        end as time_period,
        count(*) as collision_count,
        round(count(*) * 100.0 / sum(count(*)) over (), 1) as percentage
    from nyc_collisions
    group by 
        case 
            when substr(crash_time, 1, 2) between '06' and '11' then 'Morning (6am-11am)'
            when substr(crash_time, 1, 2) between '12' and '17' then 'Afternoon (12pm-5pm)'
            when substr(crash_time, 1, 2) between '18' and '21' then 'Evening (6pm-9pm)'
            else 'Night (10pm-5am)'
        end
    order by collision_count desc
""", connection)

for _, row in df.iterrows():
    bar = '█' * int(row['PERCENTAGE'] / 2)
    print(f"{row['TIME_PERIOD']:<25} {row['COLLISION_COUNT']:>6,} ({row['PERCENTAGE']:>4}%) {bar}")

# Query 3: Gender distribution
print("\n👤 COLLISIONS BY DRIVER GENDER")
print("-" * 70)

df = pd.read_sql("""
    select 
        case driver_sex
            when 'M' then 'Male'
            when 'F' then 'Female'
            else 'Unknown/Unreported'
        end as gender,
        count(*) as collision_count,
        round(count(*) * 100.0 / sum(count(*)) over (), 1) as percentage
    from nyc_collisions
    group by driver_sex
    order by collision_count desc
""", connection)

for _, row in df.iterrows():
    bar = '█' * int(row['PERCENTAGE'] / 2)
    print(f"{row['GENDER']:<25} {row['COLLISION_COUNT']:>6,} ({row['PERCENTAGE']:>4}%) {bar}")

# Query 4: Monthly trends
print("\n📅 COLLISION TRENDS BY MONTH (2024)")
print("-" * 70)

df = pd.read_sql("""
    select 
        to_char(crash_date, 'YYYY-MM') as year_month,
        count(*) as collision_count
    from nyc_collisions
    group by to_char(crash_date, 'YYYY-MM')
    order by year_month
""", connection)

for _, row in df.iterrows():
    bar = '█' * int(row['COLLISION_COUNT'] / 100)
    print(f"{row['YEAR_MONTH']}  {row['COLLISION_COUNT']:>6,} {bar}")

print("\n" + "=" * 70)

# Save results to CSV
print("\n💾 Saving results...")
output_dir = Path(__file__).parent.parent / 'output'
output_dir.mkdir(exist_ok=True)

df = pd.read_sql("""
    select 
        vehicle_type,
        count(*) as collision_count
    from nyc_collisions
    where vehicle_type is not null
    group by vehicle_type
    order by collision_count desc
""", connection)
df.to_csv(output_dir / 'vehicle_type_analysis.csv', index=False)
print(f"  ✓ Saved vehicle_type_analysis.csv ({len(df)} rows)")

df = pd.read_sql("""
    select crash_date, crash_time, vehicle_type, driver_sex
    from nyc_collisions
    order by crash_date desc
""", connection)
df.to_csv(output_dir / 'collision_details.csv', index=False)
print(f"  ✓ Saved collision_details.csv ({len(df)} rows)")

connection.close()

print("\n✓ Analysis complete!")
print(f"  Results saved to: {output_dir}/")
