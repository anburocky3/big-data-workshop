# 🔥 Experiment 6: Spark Shell – Word Count using RDDs (Docker Setup)

This experiment demonstrates how to:

- Use **Apache Spark shell in Docker**
- Read a text file from HDFS
- Split lines into words
- Count word frequencies using **RDD transformations**
- Understand Spark’s in-memory distributed processing model

---

# 🐳 1. Start Big Data Ecosystem (Docker)

```bash
docker-compose up -d
```

---

# 🧪 2. Verify Containers

```bash
docker ps
```

Ensure the following are running:

- namenode
- datanode
- resourcemanager
- spark-master
- spark-worker-1
- hive-server (optional)

---

# 🖥️ 3. Enter Spark Container

```bash
docker exec -it spark-master bash
```

---

# ⚡ 4. Start Spark Shell (Docker Correct Path)

```bash
/spark/bin/spark-shell
```

You should see:

```text
Spark context available as sc
Spark session available as spark
```

---

# 📁 5. Prepare Input File in HDFS

```shell
docker exec -it namenode bash
```

## Create sample file

```bash
echo "spark hadoop spark bigdata spark mapreduce hadoop" > input.txt
```

---

## Create HDFS directory

```bash
hdfs dfs -mkdir -p /data/spark/input
```

---

## Upload file to HDFS

```bash
hdfs dfs -put input.txt /data/spark/input/
```

---

## Verify file

```bash
hdfs dfs -cat /data/spark/input/input.txt
```

---

# ⚙️ 6. Spark RDD Word Count Program

Run inside **spark-shell**

---

## Step 1: Read file from HDFS

```scala
val data = sc.textFile("hdfs://namenode:9000/data/spark/input/input.txt")
```

---

## Step 2: Split into words

```scala
val words = data.flatMap(line => line.split(" "))
```

---

## Step 3: Map words to (word, 1)

```scala
val pairs = words.map(word => (word, 1))
```

---

## Step 4: Reduce by key

```scala
val wordCount = pairs.reduceByKey(_ + _)
```

---

## Step 5: View output

```scala
wordCount.collect()
```

---

# 📊 7. Expected Output

```text
Array((spark,3), (hadoop,2), (bigdata,1), (mapreduce,1))
```

---

# 🧠 8. Spark Processing Explanation

## 🔹 Step-by-step flow

### 1. textFile()

- Loads data from HDFS
- Creates RDD

### 2. flatMap()

- Splits sentences into words

### 3. map()

- Converts words → (word, 1)

### 4. reduceByKey()

- Aggregates counts per word

---

# ⚡ 9. RDD Transformation Flow

```text
HDFS Input File
      ↓
RDD (Lines)
      ↓
flatMap → Words
      ↓
map → (word,1)
      ↓
reduceByKey → Count
      ↓
Final Result
```

---

# 🔁 10. Save Output to HDFS (Optional)

```scala
wordCount.saveAsTextFile("hdfs://namenode:9000/data/spark/output")
```

---

## View Output

```bash
hdfs dfs -cat /data/spark/output/part-00000
```

---

# 🐳 11. Docker Commands Summary

| Task                  | Command                             |
| --------------------- | ----------------------------------- |
| Start cluster         | `docker-compose up -d`              |
| Enter Spark container | `docker exec -it spark-master bash` |
| Start Spark shell     | `/spark/bin/spark-shell`            |
| Upload file to HDFS   | `hdfs dfs -put`                     |
| View output           | `hdfs dfs -cat`                     |

---

# 🎯 Final Outcome

After completing this experiment, you will understand:

✔ Spark RDD fundamentals
✔ Functional transformations (map, flatMap, reduceByKey)
✔ Distributed in-memory processing
✔ Difference between Spark vs MapReduce
✔ Real-time data processing pipeline
