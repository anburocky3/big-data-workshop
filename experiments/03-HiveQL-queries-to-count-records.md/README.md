# 🐝 Experiment 3: Write HiveQL queries to count records, calculate average glucose levels, and filter patients with high BMI

Write HiveQL queries to:

- Count total records
- Calculate average glucose level
- Filter patients with high BMI

This is executed inside the Docker Big Data Ecosystem:
👉 [https://github.com/anburocky3/big-data-workshop](https://github.com/anburocky3/big-data-workshop)

---

# 🐳 1. Start Big Data Ecosystem (Docker)

## Step 1: Start containers

From project root:

```bash
docker-compose up -d
```

---

## Step 2: Check running containers

```bash
docker ps
```

Ensure these are running:

- namenode
- datanode
- resourcemanager
- nodemanager
- hive-server

---

> You have to attend Experiment 2 and make the patients data inserted and continue from here!

# Querying the data

## Enter Hive container

```bash id="v8k2md"
docker exec -it hive-server bash
```

---

## Step 4: Start Hive CLI

```bash
beeline -u jdbc:hive2://hive-server:10000
```

---

# 📁 2. Dataset (Unified for Both Experiments)

We use a **medical patient dataset (CSV)**:

## 🧾 patients.csv

```csv
1,Arun,45,120,180
2,Ravi,50,140,220
3,Kiran,60,160,250
4,Divya,35,110,130
5,Meena,55,150,240
```

---

## 📌 Column Meaning

| Column  | Meaning             |
| ------- | ------------------- |
| id      | Patient ID          |
| name    | Patient Name        |
| age     | Age                 |
| bmi     | Body Mass Index     |
| glucose | Blood glucose level |

---

# 📂 3. Move Data to HDFS

## Enter namenode

```bash id="hn2kq8"
docker exec -it namenode bash
```

---

## Create HDFS directory

```bash id="c8qk2w"
hdfs dfs -mkdir -p /data/hive/input/patients
```

## Write some data

```bash
echo "1,Arun,45,120,180" > patients.csv
echo "2,Ravi,50,140,220" >> patients.csv
echo "3,Kiran,60,160,250" >> patients.csv
echo "4,Divya,35,110,130" >> patients.csv
echo "5,Meena,55,150,240" >> patients.csv
```

---

## Upload CSV

```bash id="z1p8md"
hdfs dfs -put patients.csv /data/hive/input/patients/
```

---

## Verify

```bash id="k9d2wp"
hdfs dfs -ls /data/hive/input/patients/
```

## View CSV in HDFS

```bash
hdfs dfs -cat /data/hive/input/patients/patients.csv
```

---

# Create Hive Table

## Enter Hive container

```bash
docker exec -it hive-server bash
```

## Start Hive CLI (Beeline)

```bash
beeline -u jdbc:hive2://hive-server:10000
```

# 🐝 4. Create Hive Database + Table

Enter Hive (Beeline):

```sql id="h1sql"
CREATE DATABASE IF NOT EXISTS hospital;
USE hospital;
```

---

## Create External Table

```sql id="h2table"
CREATE EXTERNAL TABLE patients (
    id INT,
    name STRING,
    age INT,
    bmi INT,
    glucose INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/data/hive/input/patients';
```

## Load Data into Hive Table

Since we used **EXTERNAL TABLE**, data is already linked.

But if you want explicit loading:

```sql
LOAD DATA INPATH '/data/hive/input/patients/patients.csv'
INTO TABLE patients;
```

---

## Verify Table

```sql id="h3show"
SHOW TABLES;
```

---

## View Data

```sql id="h4select"
SELECT * FROM patients;
```

---

# 📊 5. Experiment 3 – HiveQL Analytics Queries

---

## 🧮 1. Count total records

```sql id="q1count"
SELECT COUNT(*) AS total_patients FROM patients;
```

### 📌 Output meaning:

- Gives total number of patient records in dataset

---

## 🧪 2. Average Glucose Level

\text{AVG Glucose} = \frac{\sum \text{glucose values}}{n}

```sql id="q2avg"
SELECT AVG(glucose) AS avg_glucose FROM patients;
```

### 📌 Interpretation:

- Measures overall sugar level of dataset
- Useful in medical analytics

---

## ⚖️ 3. Filter Patients with High BMI

We define:

> High BMI = BMI > 140 (dataset scale)

```sql id="q3filter"
SELECT * FROM patients WHERE bmi > 140;
```

---

## 📌 Optional: High Risk Patients (BMI + Glucose)

```sql id="q4risk"
SELECT *
FROM patients
WHERE bmi > 140 AND glucose > 200;
```

---

# 📊 6. Output Analysis

## Example Output:

### Count

```text id="o1"
5
```

### Average Glucose

```text id="o2"
196.0
```

### High BMI Patients

```text id="o3"
2 Ravi 50 140 220
3 Kiran 60 160 250
5 Meena 55 150 240
```

---

# 🧠 7. Concept Explanation

## How Hive processes this:

### 1. Data Storage

- CSV stored in HDFS

### 2. Metadata Layer

- Hive stores schema in Metastore

### 3. Query Execution

- SQL → MapReduce / Tez engine
- Distributed computation happens in background

---

# 🔁 8. Reset Experiment

```sql id="r1drop"
DROP TABLE patients;
```

```bash id="r2rm"
hdfs dfs -rm -r /data/hive/input/patients
```

---

# 🐳 9. Docker Commands Summary

| Task         | Command                                     |
| ------------ | ------------------------------------------- |
| Start system | `docker-compose up -d`                      |
| Hive shell   | `docker exec -it hive-server bash`          |
| Hadoop shell | `docker exec -it namenode bash`             |
| Beeline      | `beeline -u jdbc:hive2://hive-server:10000` |

---

# 🎯 Final Learning Outcome

After completing this lab, you will understand:

✔ Hive table creation from CSV
✔ HDFS integration with Hive
✔ SQL-based Big Data analytics
✔ Aggregate functions (COUNT, AVG)
✔ Filtering large datasets
✔ Real-world healthcare analytics use case
