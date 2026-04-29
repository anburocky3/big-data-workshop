# 🔥 Experiment 8: Descriptive Analytics using Spark (Mean, Median, Mode, Variance) + Visualization

This experiment demonstrates how to perform **basic statistical (descriptive) analytics** on a dataset using **Apache Spark DataFrame + RDD operations**, and optionally visualize results.

You will learn to compute:

- Mean
- Median
- Mode
- Variance
- Basic visualization (bar chart using Python/PySpark output)

---

# 🐳 1. Start Big Data Ecosystem (Docker)

```bash id="e1"
docker-compose up -d
```

---

# 🧪 2. Verify Containers

```bash id="e2"
docker ps
```

Ensure:

- namenode
- datanode
- spark-master
- spark-worker-1

---

# 🖥️ 3. Enter Spark Container

```bash id="e3"
docker exec -it spark-master bash
```

---

# ⚡ 4. Start Spark Shell

```bash id="e4"
/spark/bin/spark-shell
```

---

# 📁 5. Prepare Dataset (CSV Example)

We use a simple dataset of marks.

Enter namenode:

```bash id="e6"
docker exec -it namenode bash
```

## Create file

```bash id="e5"
cat > marks.csv <<EOF
name,marks
Arun,85
Bala,78
Charan,90
Deepak,88
Eswar,92
Farhan,88
Gokul,78
EOF
```

---

## Upload to HDFS

Create directory:

```bash id="e7"
hdfs dfs -mkdir -p /data/stats/input
```

Upload file:

```bash id="e8"
hdfs dfs -put marks.csv /data/stats/input/
```

Verify:

```bash id="e9"
hdfs dfs -cat /data/stats/input/marks.csv
```

---

# ⚙️ 6. Load Data in Spark DataFrame

Go back to Spark shell:

```bash id="e10"
docker exec -it spark-master bash

/spark/bin/spark-shell
```

---

## Import Spark SQL

```scala id="s1"
import spark.implicits._
import org.apache.spark.sql.functions._
```

---

## Load CSV

```scala id="s2"
val df = spark.read.option("header", "true").option("inferSchema", "true").csv("hdfs://namenode:9000/data/stats/input/marks.csv")

df.show()
```

---

# 📊 7. Descriptive Analytics

---

## 🔹 Mean (Average)

\text{Mean} = \frac{\sum x_i}{n}

```scala id="s3"
df.select(avg("marks")).show()
```

---

## 🔹 Median

Spark does not have direct median, so we compute using ordering:

```scala id="s4"
df.stat.approxQuantile("marks", Array(0.5), 0.0)
```

---

## 🔹 Mode (Most Frequent Value)

```scala id="s5"
df.groupBy("marks").count().orderBy(desc("count")).show(1)
```

---

## 🔹 Variance

\text{Variance} = \frac{1}{n}\sum (x_i - \mu)^2

```scala id="s6"
df.select(var_pop("marks")).show()
```

---

## 🔹 Standard Deviation (Optional)

```scala id="s7"
df.select(stddev("marks")).show()
```

---

# 📈 8. Visualization (Simple Approach)

Spark does not directly plot graphs, so we collect data and visualize using Python.

---

## Step 1: Extract data

```scala id="s8"
val marks = df.select("marks").as[Int].collect()
marks.foreach(println)
```

---

## Step 2: Export for visualization

```scala id="s9"
df.write.mode("overwrite").csv("hdfs://namenode:9000/data/stats/output")
```

---

# 🐍 9. Visualization using Python (Outside Spark)

Inside host machine:

```bash id="e11"
docker cp namenode:/data/stats/output ./output
```

---

## Python Visualization Code

Perfect — this is exactly the right Docker mindset 👍

Since your **namenode container doesn’t have Python**, the correct approach is:

👉 Export data from HDFS → move to host → run Python locally

I’ll give you a clean, **lab-ready workflow**.

---

# 🚀 STEP 1: Go to namenode and locate output in HDFS

```bash id="s1"
docker exec -it namenode bash
```

---

## Check HDFS output directory

```bash id="s2"
hdfs dfs -ls /data/stats/output
```

You should see something like:

```
part-00000
part-00001 (optional)
_SUCCESS
```

---

# 📥 STEP 2: Copy HDFS output to container local filesystem

```bash id="s3"
hdfs dfs -get /data/stats/output /root/output
```

Now verify:

```bash id="s4"
ls /root/output
```

---

# 📤 STEP 3: Copy data from container → HOST machine

Exit container (optional):

```bash id="s5"
exit
```

Now run from HOST terminal:

```bash id="s6"
docker cp namenode:/root/output ./output
```

---

# 📁 STEP 4: Check files on host

```bash id="s7"
ls output
```

You should see:

```
part-00000
_SUCCESS
```

---

# 🐍 STEP 5: Run Python visualization on HOST machine

Now install dependencies (if not installed):

```bash id="s8"
pip install pandas matplotlib
```

---

## Create Python script

```bash id="s9"
nano visualize.py
```

OR (no nano needed):

```bash id="s10"
cat > visualize.py <<EOF
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("output/part-00000")

plt.bar(df["name"], df["marks"])
plt.title("Student Marks Distribution")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
EOF
```

---

# ▶️ STEP 6: Run Python script

```bash id="s11"
python visualize.py
```

---

# 📊 10. Expected Outputs

## Mean

```text id="o1"
84.4
```

---

## Median

```text id="o2"
88
```

---

## Mode

```text id="o3"
88
```

---

## Variance

```text id="o4"
~22.8 (approx)
```

---

# 🧠 11. Concept Explanation

## 🔹 Mean

Average of all values

## 🔹 Median

Middle value after sorting

## 🔹 Mode

Most frequently occurring value

## 🔹 Variance

Measures spread of data

---

# ⚡ 12. Data Flow

```text id="flow8"
CSV (HDFS)
   ↓
Spark DataFrame
   ↓
Statistical functions
   ↓
RDD/collect()
   ↓
Python visualization
```

---

# 🐳 13. Docker Commands Summary

| Task          | Command                             |
| ------------- | ----------------------------------- |
| Start cluster | `docker-compose up -d`              |
| Enter Spark   | `docker exec -it spark-master bash` |
| Start shell   | `/spark/bin/spark-shell`            |
| Enter HDFS    | `docker exec -it namenode bash`     |
| Upload file   | `hdfs dfs -put`                     |
| Copy data     | `docker cp`                         |

---

# 🎯 Final Outcome

After completing this experiment, you will understand:

✔ Descriptive analytics using Spark
✔ Statistical functions in DataFrames
✔ Approximate median calculation
✔ Mode using grouping
✔ Variance and standard deviation
✔ Basic visualization workflow

---
