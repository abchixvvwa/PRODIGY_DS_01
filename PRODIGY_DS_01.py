import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# ── Dataset: World Bank Population Data (2022) ────────────────────────────
data = {
    'Country': ['China','India','USA','Indonesia','Pakistan','Brazil','Nigeria','Bangladesh',
                'Russia','Ethiopia','Mexico','Japan','Philippines','Egypt','DR Congo',
                'Vietnam','Iran','Turkey','Germany','Thailand','UK','France','Tanzania',
                'South Africa','Myanmar','Kenya','South Korea','Colombia','Spain','Uganda'],
    'Region': ['Asia','Asia','Americas','Asia','Asia','Americas','Africa','Asia',
               'Europe','Africa','Americas','Asia','Asia','Africa','Africa',
               'Asia','Asia','Europe','Europe','Asia','Europe','Europe','Africa',
               'Africa','Asia','Africa','Asia','Americas','Europe','Africa'],
    'Population_2022': [1412600000,1417173173,338289857,275501339,229488994,215313498,
                        218541212,169356251,144713314,123379924,127504125,125124989,
                        115559009,105914499,99010212,98186989,87923432,85341241,
                        84270625,71697030,67508936,67897000,63298550,59893885,
                        54409800,54027487,51815810,51874024,47432805,47249585],
    'Median_Age': [38.4,28.2,38.3,29.7,23.4,33.5,18.1,27.6,39.6,19.8,
                   29.3,48.4,24.1,24.9,18.8,30.9,32.4,32.2,45.7,40.1,
                   40.5,41.7,18.7,27.6,28.9,20.3,43.7,30.9,44.9,17.0],
    'Gender_M_pct': [51.2,51.9,49.5,50.2,51.0,49.7,50.3,50.1,46.3,50.0,
                     49.5,48.9,49.5,50.8,50.6,49.5,50.5,50.3,49.4,49.3,
                     49.4,48.5,50.3,49.8,50.9,50.1,50.0,49.6,49.3,50.7]
}

df = pd.DataFrame(data)
df['Population_M'] = df['Population_2022'] / 1e6
df['Gender_F_pct'] = 100 - df['Gender_M_pct']

print(df[['Country', 'Population_M', 'Median_Age', 'Gender_M_pct']].to_string(index=False))

# ── Plot Setup ────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(20, 16), facecolor='#0D1117')
fig.suptitle('World Population Data Analysis\nProdigy InfoTech — Task 01 | Data Science Internship',
             fontsize=22, fontweight='bold', color='white', y=0.98)

axes_color = '#161B22'
text_color = '#E6EDF3'
accent1 = '#58A6FF'
accent2 = '#3FB950'
accent3 = '#FF7B72'
accent4 = '#FFA657'

# ── Plot 1: Bar Chart — Top 15 Countries by Population ───────────────────
ax1 = fig.add_subplot(2, 2, 1)
ax1.set_facecolor(axes_color)
top15 = df.nlargest(15, 'Population_M')
colors = plt.cm.Blues(np.linspace(0.4, 0.9, 15))[::-1]
bars = ax1.barh(top15['Country'], top15['Population_M'], color=colors, edgecolor='none', height=0.7)
ax1.set_xlabel('Population (Millions)', color=text_color, fontsize=11)
ax1.set_title('Top 15 Most Populous Countries (2022)', color=text_color, fontsize=13, fontweight='bold', pad=12)
ax1.tick_params(colors=text_color)
ax1.spines['top'].set_visible(False); ax1.spines['right'].set_visible(False)
ax1.spines['left'].set_color('#30363D'); ax1.spines['bottom'].set_color('#30363D')
for bar, val in zip(bars, top15['Population_M']):
    ax1.text(bar.get_width() + 10, bar.get_y() + bar.get_height()/2,
             f'{val:.0f}M', va='center', color=accent1, fontsize=8.5, fontweight='bold')
ax1.set_xlim(0, 1700)

# ── Plot 2: Histogram — Median Age Distribution ───────────────────────────
ax2 = fig.add_subplot(2, 2, 2)
ax2.set_facecolor(axes_color)
ax2.hist(df['Median_Age'], bins=10, edgecolor='#0D1117', linewidth=1.5, color=accent2, alpha=0.85)
ax2.axvline(df['Median_Age'].mean(), color=accent4, linewidth=2.5, linestyle='--', label=f'Mean: {df["Median_Age"].mean():.1f} yrs')
ax2.axvline(df['Median_Age'].median(), color=accent3, linewidth=2.5, linestyle=':', label=f'Median: {df["Median_Age"].median():.1f} yrs')
ax2.set_xlabel('Median Age (Years)', color=text_color, fontsize=11)
ax2.set_ylabel('Number of Countries', color=text_color, fontsize=11)
ax2.set_title('Distribution of Median Age Across Countries', color=text_color, fontsize=13, fontweight='bold', pad=12)
ax2.tick_params(colors=text_color)
ax2.spines['top'].set_visible(False); ax2.spines['right'].set_visible(False)
ax2.spines['left'].set_color('#30363D'); ax2.spines['bottom'].set_color('#30363D')
ax2.legend(facecolor='#21262D', edgecolor='#30363D', labelcolor=text_color, fontsize=10)

# ── Plot 3: Bar Chart — Population by Region ──────────────────────────────
ax3 = fig.add_subplot(2, 2, 3)
ax3.set_facecolor(axes_color)
region_pop = df.groupby('Region')['Population_M'].sum().sort_values(ascending=False)
region_colors = [accent1, accent2, accent3, accent4, '#BC8CFF']
bars3 = ax3.bar(region_pop.index, region_pop.values, color=region_colors[:len(region_pop)], edgecolor='none', width=0.6)
ax3.set_xlabel('Region', color=text_color, fontsize=11)
ax3.set_ylabel('Total Population (Millions)', color=text_color, fontsize=11)
ax3.set_title('Total Population by World Region (2022)', color=text_color, fontsize=13, fontweight='bold', pad=12)
ax3.tick_params(colors=text_color)
ax3.spines['top'].set_visible(False); ax3.spines['right'].set_visible(False)
ax3.spines['left'].set_color('#30363D'); ax3.spines['bottom'].set_color('#30363D')
for bar in bars3:
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 30,
             f'{bar.get_height():.0f}M', ha='center', color=text_color, fontsize=9, fontweight='bold')

# ── Plot 4: Stacked Bar — Gender Distribution ─────────────────────────────
ax4 = fig.add_subplot(2, 2, 4)
ax4.set_facecolor(axes_color)
top10 = df.nlargest(10, 'Population_M').sort_values('Population_M')
ax4.barh(top10['Country'], top10['Gender_M_pct'], color=accent1, label='Male %', alpha=0.9, height=0.6)
ax4.barh(top10['Country'], top10['Gender_F_pct'], left=top10['Gender_M_pct'], color='#F778BA', label='Female %', alpha=0.9, height=0.6)
ax4.axvline(50, color='white', linewidth=1, linestyle='--', alpha=0.5)
ax4.set_xlabel('Gender Distribution (%)', color=text_color, fontsize=11)
ax4.set_title('Gender Distribution — Top 10 Countries', color=text_color, fontsize=13, fontweight='bold', pad=12)
ax4.tick_params(colors=text_color)
ax4.spines['top'].set_visible(False); ax4.spines['right'].set_visible(False)
ax4.spines['left'].set_color('#30363D'); ax4.spines['bottom'].set_color('#30363D')
ax4.set_xlim(0, 100)
ax4.legend(facecolor='#21262D', edgecolor='#30363D', labelcolor=text_color, fontsize=10)

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig('task01_visualization.png', dpi=150, bbox_inches='tight', facecolor='#0D1117')
plt.show()
print('Done! Chart saved as task01_visualization.png')
