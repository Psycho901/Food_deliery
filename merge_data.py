import pandas as pd
import sqlite3

orders = pd.read_csv("orders.csv")
users = pd.read_json("users.json")

conn = sqlite3.connect("restaurants.db")
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS restaurants")

with open("restaurants.sql", "r") as f:
    conn.executescript(f.read())

restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

merged = orders.merge(users, on="user_id", how="left")
final_df = merged.merge(restaurants, on="restaurant_id", how="left")

final_df = final_df.drop(columns=['restaurant_name_x'])
final_df = final_df.rename(columns={'restaurant_name_y': 'restaurant_name'})

final_df['order_date'] = pd.to_datetime(final_df['order_date'], format='%d-%m-%Y')

print(final_df.columns)

final_df.to_csv("final_food_delivery_dataset.csv", index=False)
