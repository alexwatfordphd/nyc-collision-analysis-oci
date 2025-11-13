"""
Load NYC collision data into Oracle Autonomous Database.

This script:
1. Connects to Oracle Database using python-oracledb
2. Creates the collisions table with indexes
3. Loads CSV data from the data/ directory
4. Validates the data load
"""

import oracledb
import pandas as pd
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database connection details
username = os.getenv('DB_USERNAME')
password = os.getenv('DB_PASSWORD')
dsn = os.getenv('DB_DSN')
wallet_location = os.getenv('WALLET_LOCATION')
wallet_password = os.getenv('WALLET_PASSWORD')

print("=" * 60)
print("NYC COLLISION DATA LOAD")
print("=" * 60)

# Connect to database
print("\nConnecting to database...")
connection = oracledb.connect(
    user=username,
    password=password,
    dsn=dsn,
    config_dir=wallet_location,
    wallet_location=wallet_location,
    wallet_password=wallet_password
)
print(f"✓ Connected to Oracle Database")

# Create table
print("\nCreating table...")
with connection.cursor() as cursor:
    
    # Drop table if exists
    cursor.execute("""
        begin
            execute immediate 'drop table nyc_collisions';
            exception when others then if sqlcode <> -942 then raise; end if;
        end;""")
    
    # Create table
    cursor.execute("""
        create table nyc_collisions (
            collision_id number generated always as identity primary key,
            crash_date date,
            crash_time varchar2(10),
            vehicle_type varchar2(100),
            vehicle_make varchar2(100),
            driver_sex varchar2(10),
            load_timestamp timestamp default current_timestamp)""")
    
    # Create indexes
    cursor.execute("create index idx_crash_date on nyc_collisions(crash_date)")
    cursor.execute("create index idx_vehicle_type on nyc_collisions(vehicle_type)")
    
    print("✓ Table and indexes created")

# Load CSV data
print("\nLoading CSV data...")
csv_path = Path(__file__).parent.parent / 'data' / 'NYC_collisions_2024.csv'
df = pd.read_csv(csv_path)

print(f"  Read {len(df):,} rows from CSV")

# Clean data
df = df.dropna(subset=['CRASH_DATE', 'VEHICLE_TYPE'])
df['CRASH_TIME'] = df['CRASH_TIME'].fillna('00:00')
df['VEHICLE_MAKE'] = df['VEHICLE_MAKE'].fillna('Unknown')
df['DRIVER_SEX'] = df['DRIVER_SEX'].fillna('U')

# Convert date format
df['CRASH_DATE'] = pd.to_datetime(df['CRASH_DATE'], format='%m/%d/%Y').dt.strftime('%m/%d/%Y')

print(f"  Cleaned to {len(df):,} rows")

# Insert data
print("\nInserting data...")
with connection.cursor() as cursor:
    
    rows = [(row['CRASH_DATE'], row['CRASH_TIME'], row['VEHICLE_TYPE'], 
             row['VEHICLE_MAKE'], row['DRIVER_SEX']) 
            for _, row in df.iterrows()]
    
    cursor.executemany("""
        insert into nyc_collisions (crash_date, crash_time, vehicle_type, vehicle_make, driver_sex)
        values (to_date(:1, 'MM/DD/YYYY'), :2, :3, :4, :5)""", rows)
    
    print(f"✓ Inserted {cursor.rowcount:,} rows")

connection.commit()

# Verify
print("\nVerifying data load...")
with connection.cursor() as cursor:
    
    cursor.execute("select count(*) from nyc_collisions")
    count = cursor.fetchone()[0]
    print(f"  Total rows: {count:,}")
    
    cursor.execute("""
        select to_char(min(crash_date), 'MM/DD/YYYY'), 
               to_char(max(crash_date), 'MM/DD/YYYY')
        from nyc_collisions""")
    earliest, latest = cursor.fetchone()
    print(f"  Date range: {earliest} to {latest}")
    
    cursor.execute("select count(distinct vehicle_type) from nyc_collisions")
    types = cursor.fetchone()[0]
    print(f"  Vehicle types: {types}")

connection.close()

print("\n" + "=" * 60)
print("✓ DATA LOAD COMPLETE!")
print("=" * 60)
print("\nNext step: Run analyze_data.py")

