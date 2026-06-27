import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import geopandas as gpd
import contextily as ctx

# خوندن فایل شهرها
df = pd.read_csv('15 cities of Iran.csv')

# رسم نقشه
fig, ax = plt.subplots(figsize=(14, 12))

# حباب‌ها (اندازه = جمعیت)
scatter = ax.scatter(df['Longitude (E)'], df['Latitude (N)'],
                      s=df['Population (2026 est.)']/10000,
                      c=df['Population (2026 est.)'],
                      cmap='Reds', alpha=0.8, edgecolors='black', linewidth=2, zorder=5)

# نوشتن اسم شهرها
for i, row in df.iterrows():
    ax.annotate(row['City'], (row['Longitude (E)'], row['Latitude (N)']),
                 fontsize=10, ha='center', va='bottom', fontweight='bold',
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="white", alpha=0.8), zorder=6)

# تنظیمات نقشه
ax.set_xlabel('Longitude (East)', fontsize=12)
ax.set_ylabel('Latitude (North)', fontsize=12)
ax.set_title('Iran Cities Population Map', fontsize=15)
ax.set_xlim(44, 62)
ax.set_ylim(25, 40)

# اضافه کردن نقشه زمینه ایران (نیاز به اینترنت)
ctx.add_basemap(ax, crs='EPSG:4326', source=ctx.providers.CartoDB.Voyager)

# رنگ‌بار
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Population', fontsize=11)

plt.tight_layout()
plt.show()