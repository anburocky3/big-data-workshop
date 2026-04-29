# 🐝 Experiment 2: Create Hive Table from CSV File and Load Data

This experiment demonstrates how to:

- Create a Hive table
- Load a CSV file into Hive (HDFS-based ingestion)
- Query structured data using HiveQL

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

# 📁 2. Prepare CSV File

## Sample CSV Data

We will create a patient dataset.

Inside **namenode container OR shared volume folder**:

```bash
docker exec -it namenode bash
```

```bash
echo "1,Arun,45,120,180" > patients.csv
echo "2,Ravi,50,140,220" >> patients.csv
echo "3,Kiran,60,160,250" >> patients.csv
echo "4,Divya,35,110,130" >> patients.csv
echo "5,Meena,55,150,240" >> patients.csv
```

---

## Move file to HDFS

Create HDFS directory:

```bash
hdfs dfs -mkdir -p /data/hive/input/patients
```

Upload CSV:

```bash
hdfs dfs -put patients.csv /data/hive/input/patients/
```

Verify:

```bash
hdfs dfs -ls /data/hive/input/patients/
```

---

## View CSV in HDFS

```bash
hdfs dfs -cat /data/hive/input/patients/patients.csv
```

---

# 🐝 3. Create Hive Table

## Enter Hive container

```bash
docker exec -it hive-server bash
```

## Start Hive CLI (Beeline)

```bash
beeline -u jdbc:hive2://hive-server:10000
```

If successful, you will see:

```
Connected to: Apache Hive (version 2.3.2)
```

Go to Hive CLI (Beeline):

```sql
CREATE DATABASE IF NOT EXISTS hospital;
USE hospital;
```

---

## Create External Table from CSV

```sql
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

---

## Verify Table

```sql
SHOW TABLES;
```

---

# 📊 4. Load Data into Hive Table

Since we used **EXTERNAL TABLE**, data is already linked.

But if you want explicit loading:

```sql
LOAD DATA INPATH '/data/hive/input/patients/patients.csv'
INTO TABLE patients;
```

---

# 📌 5. Query Data

## View all records

```sql
SELECT * FROM patients;
```

---

## Count total records

```sql
SELECT * FROM patients WHERE age > 40;
```

---

# 🧠 6. Data Analysis Explanation

### Input (CSV)

```
1,Arun,45,120,180
2,Ravi,50,140,220
3,Kiran,60,160,250
4,Divya,35,110,130
5,Meena,55,150,240
```

### Hive Processing:

- Reads structured CSV
- Converts into columns (id, name, marks)
- Stores metadata in Hive Metastore
- Enables SQL-like queries

### Output:

```
+----+-------+-------+
| id | name  | marks |
+----+-------+-------+
|1 | Arun | 45 | 120 | 180 |
|2 | Ravi | 50 | 140 | 220 |
|3 | Kiran | 60 | 160 | 250 |
|4 | Divya | 35 | 110 | 130 |
|5 | Meena | 55 | 150 | 240 |
+----+-------+-------+
```

---

# 🔁 7. Re-run Experiment (Reset Data)

If table already exists:

```sql
DROP TABLE patients;
```

If HDFS data exists:

```bash
hdfs dfs -rm -r /data/hive/input
```

---

# 🐳 8. Docker Commands Summary

| Task          | Command                                     |
| ------------- | ------------------------------------------- |
| Start cluster | `docker-compose up -d`                      |
| Enter Hive    | `docker exec -it hive-server bash`          |
| Enter Hadoop  | `docker exec -it namenode bash`             |
| Start Beeline | `beeline -u jdbc:hive2://hive-server:10000` |
| Check HDFS    | `hdfs dfs -ls /data/hive/input`             |

---

# 📌 9. Key Concepts Learned

- Hive table creation
- External table mapping with HDFS
- CSV-based structured data ingestion
- HiveQL query execution
- Metadata-driven storage system

---

# 🎯 Final Outcome

After completing this experiment, you will understand:

✔ How Hive converts CSV into structured table
✔ How HDFS integrates with Hive
✔ How SQL queries run on Big Data
✔ How external tables work

---

# 🚀 Bonus Upgrade (Optional Lab Extension)

If you want to extend this experiment:

### 1. Partitioned Table

```sql
PARTITIONED BY (year INT)
```

### 2. Bucketed Table

```sql
CLUSTERED BY (id) INTO 4 BUCKETS
```

### 3. Load Large Dataset (real-world CSV)

- Sales data
- IoT sensor data
- Logs dataset
