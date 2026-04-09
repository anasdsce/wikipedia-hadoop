# Wikipedia Big Data Analysis with Hadoop & Python

An end-to-end data engineering pipeline that processes hourly Wikipedia pageview logs (3.5+ million records) to identify trending topics and traffic patterns using a native Hadoop MapReduce cluster.

## 🚀 The Tech Stack
* **Infrastructure:** Native Apache Hadoop 3.3.x (HDFS & YARN) running on **WSL2 (Ubuntu)**.
* **Processing:** Python-based MapReduce Streaming (Mapper & Reducer).
* **Environment:** Windows 11 with WSL2 integration, Python 3.x.
* **Visualization:** Pandas, Matplotlib, Seaborn, and WordCloud.

## 📊 Insights & Findings
* **Traffic Distribution:** Analyzed 5 hours of global traffic to identify peak usage windows.
* **Top Content:** Identified the "Main Page" and "Special:Search" as the primary entry points, followed by trending news topics.
* **Data Volume:** Processed over 120MB of raw `.gz` logs into aggregated insights.

## 📁 Project Structure
```text
wikipedia-hadoop/
├── mapreduce/            # Python Mapper & Reducer scripts
├── data/
│   ├── raw/              # Initial .gz datasets
│   └── results/          # Final .tsv outputs and .png charts
├── visualize.py          # Master visualization script
└── README.md

🛠️ How to Run
1. Start Hadoop Services: start-dfs.sh and start-yarn.sh.

2. HDFS Setup: Upload logs using hadoop fs -put.

3. Execute MapReduce: 
        hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -files mapreduce/mapper_hourly.py,mapreduce/reducer_hourly.py \
  -mapper "python3 mapper_hourly.py" \
  -reducer "python3 reducer_hourly.py" \
  -input /user/root/wikipedia/pageviews/* \
  -output /user/root/wikipedia/output/hourly_top

4. Visualize: Run python visualize.py to generate the analytical plots.
