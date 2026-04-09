import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from wordcloud import WordCloud
import os

# Create directory for results
os.makedirs("data/results", exist_ok=True)

# 1. LOAD DATA
try:
    # We use the hourly_top file because it contains enough info for all charts
    df = pd.read_csv("data/results/hourly_top.tsv", sep="\t", names=["hour", "article", "views"])
    print("✅ Data loaded successfully.")
except Exception as e:
    print(f"❌ Error loading data: {e}. Ensure data/results/hourly_top.tsv exists.")
    exit()

# --- CHART 1: TOP 25 ARTICLES (Horizontal Bar) ---
df_total = df.groupby("article")["views"].sum().reset_index()
df_top25 = df_total.sort_values("views", ascending=False).head(25)

plt.figure(figsize=(12, 8))
plt.barh(df_top25["article"][::-1], df_top25["views"][::-1], color="#4C72B0")
plt.xlabel("Total Page Views")
plt.title("Top 25 Most-Viewed English Wikipedia Articles")
plt.gca().xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
plt.tight_layout()
plt.savefig("data/results/top25_articles.png")
print("✅ Saved: top25_articles.png")

# --- CHART 2: TRAFFIC BY HOUR (Line Chart) ---
hourly_traffic = df.groupby("hour")["views"].sum().reset_index()
plt.figure(figsize=(10, 5))
plt.plot(hourly_traffic["hour"], hourly_traffic["views"], marker="o", color="#DD8452", linewidth=2)
plt.fill_between(hourly_traffic["hour"], hourly_traffic["views"], alpha=0.2, color="#DD8452")
plt.xlabel("Hour of Day (UTC)")
plt.ylabel("Total Views")
plt.title("Wikipedia Traffic Distribution by Hour")
plt.xticks(hourly_traffic["hour"])
plt.tight_layout()
plt.savefig("data/results/traffic_by_hour.png")
print("✅ Saved: traffic_by_hour.png")

# --- CHART 3: TOPIC WORD CLOUD ---
word_data = df.groupby("article")["views"].sum().to_dict()
wordcloud = WordCloud(width=1000, height=500, background_color='white', colormap='viridis').generate_from_frequencies(word_data)
plt.figure(figsize=(15, 8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title("Wikipedia Topic Popularity Cloud")
plt.savefig("data/results/wordcloud.png")
print("✅ Saved: wordcloud.png")

# --- CHART 4: HOURLY DENSITY HEATMAP ---
top_15_names = df_total.nlargest(15, "views")["article"]
df_top15 = df[df['article'].isin(top_15_names)]
pivot_df = df_top15.pivot_table(index='article', columns='hour', values='views', aggfunc='sum')

plt.figure(figsize=(14, 8))
sns.heatmap(pivot_df, annot=False, cmap="YlGnBu", cbar_kws={'label': 'View Count'})
plt.title("Hourly View Density for Top 15 Articles")
plt.xlabel("Hour of Day (UTC)")
plt.ylabel("Article Name")
plt.tight_layout()
plt.savefig("data/results/heatmap.png")
print("✅ Saved: heatmap.png")

print("\n🚀 All visualizations complete! Check your 'data/results' folder.")
plt.show()