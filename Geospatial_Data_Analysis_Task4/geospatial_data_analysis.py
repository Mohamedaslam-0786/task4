# Geospatial Data Analysis
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

df = pd.read_csv("sales_location_data.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())

region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))
region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()

region_analysis = df.groupby('Region').agg({
    'Demand':'mean',
    'StoreCount':'mean'
})

print(region_analysis)

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap='coolwarm')
plt.title("Correlation Matrix")
plt.show()

map_center = [df['Latitude'].mean(),
              df['Longitude'].mean()]

sales_map = folium.Map(location=map_center, zoom_start=5)

for _, row in df.iterrows():
    folium.Marker(
        [row['Latitude'], row['Longitude']],
        popup=f"Region: {row['Region']}<br>Sales: {row['Sales']}"
    ).add_to(sales_map)

sales_map.save("sales_map.html")

print("Map saved as sales_map.html")
