import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import json

# Set aesthetic style
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12

def run_analysis():
    print("--- Prompt 1: Load & Explore ---")
    file_path = 'data/01-01-2022.csv'
    df = pd.read_csv(file_path)
    print(f"Shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"Missing Values:\n{df.isnull().sum()}")
    print("First 5 rows:")
    print(df.head())

    print("\n--- Prompt 2: Clean Data ---")
    shape_before = df.shape
    # Drop rows where Confirmed, Deaths, or Recovered are null
    df = df.dropna(subset=['Confirmed', 'Deaths', 'Recovered']).reset_index(drop=True)
    shape_after = df.shape
    print(f"Shape before: {shape_before}, after: {shape_after}")

    print("\n--- Prompt 3: Top 10 Countries ---")
    country_df = df.groupby('Country_Region')[['Confirmed', 'Deaths', 'Recovered']].sum()
    country_df = country_df.sort_values(by='Confirmed', ascending=False)
    top10 = country_df.head(10)
    print(top10)

    # Visualization tasks
    # Prompt 4: Bar Chart
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top10['Confirmed'], y=top10.index, hue=top10.index, palette='viridis', legend=False)
    plt.title('Top 10 Countries by Confirmed COVID Cases', fontsize=16, pad=20)
    plt.xlabel('Confirmed Cases', fontsize=12)
    plt.ylabel('Country', fontsize=12)
    plt.tight_layout()
    plt.savefig('top_10_confirmed.png')
    plt.close()

    # Prompt 5: Death Rate
    country_df['Death_Rate'] = (country_df['Deaths'] / country_df['Confirmed']) * 100
    top10_death_rate = country_df.sort_values(by='Death_Rate', ascending=False).head(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top10_death_rate['Death_Rate'], y=top10_death_rate.index, hue=top10_death_rate.index, palette='rocket', legend=False)
    plt.title('Top 10 Countries by Death Rate (%)', fontsize=16, pad=20)
    plt.xlabel('Death Rate (%)', fontsize=12)
    plt.ylabel('Country', fontsize=12)
    plt.tight_layout()
    plt.savefig('top_10_death_rate.png')
    plt.close()

    # Prompt 6: Pie Chart
    top5 = country_df.head(5)
    rest_val = country_df.iloc[5:]['Confirmed'].sum()
    labels = top5.index.tolist() + ['Rest of World']
    sizes = top5['Confirmed'].tolist() + [rest_val]
    
    plt.figure(figsize=(10, 8))
    colors = sns.color_palette('pastel')[0:6]
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140, colors=colors, shadow=True, explode=[0.1 if i < 5 else 0 for i in range(6)])
    plt.title('Share of Confirmed Cases: Top 5 vs Rest of World', fontsize=16)
    plt.legend(loc='lower left', bbox_to_anchor=(1, 0.5))
    plt.tight_layout()
    plt.savefig('cases_pie_chart.png')
    plt.close()

    # Prompt 7: Recovery vs Death
    top10_comp = country_df.head(10)
    top10_comp[['Recovered', 'Deaths']].plot(kind='bar', figsize=(12, 7), color=['#2ecc71', '#e74c3c'])
    plt.title('Recovered vs Deaths for Top 10 Countries', fontsize=16)
    plt.xlabel('Country', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.xticks(rotation=45)
    plt.legend(['Recovered', 'Deaths'])
    plt.tight_layout()
    plt.savefig('recovered_vs_deaths.png')
    plt.close()

    # Prompt 8: Heatmap
    plt.figure(figsize=(10, 8))
    # Ensure columns exist
    cols = [c for c in ['Confirmed', 'Deaths', 'Recovered', 'Active'] if c in df.columns]
    corr = df[cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Correlation Heatmap of COVID-19 Metrics', fontsize=16)
    plt.tight_layout()
    plt.savefig('correlation_heatmap.png')
    plt.close()

    return top10, top10_death_rate

if __name__ == "__main__":
    run_analysis()
