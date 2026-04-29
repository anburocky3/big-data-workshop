# 🔥 Experiment 7: Spark DataFrame – CSV Processing with Filtering, Grouping & Aggregation

This experiment demonstrates how to:

- Load a **CSV file into Spark DataFrame**
- Apply **filtering operations**
- Perform **grouping and aggregation**
- Understand structured data processing using Spark SQL

---

# 🐳 1. Start Big Data Ecosystem (Docker)

```bash id="d1"
docker-compose up -d
```

---

# 🧪 2. Verify Containers

```bash id="d2"
docker ps
```

Ensure:

- namenode
- datanode
- spark-master
- spark-worker-1

---

# 🖥️ 3. Enter Spark Container

```bash id="d3"
docker exec -it spark-master bash
```

---

# ⚡ 4. Start Spark Shell (Docker Correct Path)

```bash id="d4"
/spark/bin/spark-shell
```

---

# 📁 5. Prepare CSV File

## Create sample CSV file (on host or inside container)

```bash id="d6"
docker exec -it namenode bash
```

We will simulate a dataset:

```bash id="d5"
cat > students.csv <<EOF
id,name,department,marks
1,Arun,CSE,85
2,Bala,CSE,78
3,Charan,ECE,90
4,Deepak,ECE,88
5,Eswar,CSE,92
EOF
```

---

## Upload to HDFS

First enter namenode:

Create directory:

```bash id="d7"
hdfs dfs -mkdir -p /data/spark/csv
```

Upload file:

```bash id="d8"
hdfs dfs -put students.csv /data/spark/csv/
```

Verify:

```bash id="d9"
hdfs dfs -cat /data/spark/csv/students.csv
```

---

# ⚙️ 6. Load CSV into Spark DataFrame

Now go back to Spark shell:

```bash id="d10"
docker exec -it spark-master bash
/spark/bin/spark-shell
```

---

## Step 1: Import Spark SQL

```scala id="s1"
import spark.implicits._
```

---

## Step 2: Read CSV from HDFS

```scala id="s2"
val df = spark.read.option("header", "true").option("inferSchema", "true").csv("hdfs://namenode:9000/data/spark/csv/students.csv")
```

---

## Step 3: Show Data

```scala id="s3"
df.show()
```

---

# 🔍 7. Filtering Operation

## Example: Students with marks > 85

```scala id="s4"
val filteredDF = df.filter($"marks" > 85)
filteredDF.show()
```

---

# 📊 8. Grouping Operation

## Group by Department

```scala id="s5"
val groupedDF = df.groupBy("department")
groupedDF.count().show()
```

---

# 📈 9. Aggregation Operation

## Average Marks by Department

```scala id="s6"
val aggDF = df.groupBy("department").agg(avg("marks").as("avg_marks"))

aggDF.show()
```

---

## Maximum Marks per Department

```scala id="s7"
df.groupBy("department").agg(max("marks").as("max_marks")).show()
```

---

# 📊 10. Expected Output

## Filtered Data

```text id="o1"
Arun   CSE 85
Charan ECE 90
Deepak ECE 88
Eswar  CSE 92
```

---

## Group Count

```text id="o2"
CSE  3
ECE  2
```

---

## Average Marks

```text id="o3"
CSE  85
ECE  89
```

---

# 🧠 11. Concept Explanation

## 🔹 DataFrame

Structured distributed data (like SQL table)

## 🔹 filter()

Selects rows based on condition

## 🔹 groupBy()

Groups similar records

## 🔹 agg()

Performs aggregation (avg, sum, max, min)

---

# ⚡ 12. Data Flow

```text id="flow7"
CSV File (HDFS)
      ↓
Spark DataFrame
      ↓
filter()
      ↓
groupBy()
      ↓
agg()
      ↓
Result Table
```

---

# 🐳 13. Docker Commands Summary

| Task              | Command                             |
| ----------------- | ----------------------------------- |
| Start cluster     | `docker-compose up -d`              |
| Enter Spark       | `docker exec -it spark-master bash` |
| Start Spark shell | `/spark/bin/spark-shell`            |
| Enter HDFS        | `docker exec -it namenode bash`     |
| Upload file       | `hdfs dfs -put`                     |

---

# 🎯 Final Outcome

After completing this experiment, you will understand:

✔ Spark DataFrames
✔ Structured data processing
✔ Filtering techniques
✔ Grouping & aggregation
✔ SQL-like analytics in Spark

---
