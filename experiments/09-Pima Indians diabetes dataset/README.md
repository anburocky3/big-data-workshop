# 🧠🔥 Experiment 9: Pima Indians Diabetes Dataset – End-to-End EDA + Machine Learning (Spark + Python)

## 🎯 Objective

To perform **Exploratory Data Analysis (EDA)** and build a **basic Logistic Regression model** on the Pima Indians Diabetes dataset using:

- Data Loading & Cleaning
- Descriptive Statistics
- Data Visualization (Histograms, Boxplots)
- Correlation Analysis & Heatmap
- Feature Analysis
- Simple Machine Learning Model (Logistic Regression)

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

OR for ML part we will also use Python:

```bash id="e5"
pyspark
```

---

# 📁 5. Dataset Setup (Pima Indians Diabetes)

You can download dataset:

👉 [https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database)

---

## Create dataset file

```bash id="e7"
docker exec -it namenode bash
```

```bash id="e6"
cat > diabetes.csv <<EOF
Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome
6,148,72,35,0,33.6,0.627,50,1
1,85,66,29,0,26.6,0.351,31,0
8,183,64,0,0,23.3,0.672,32,1
1,89,66,23,94,28.1,0.167,21,0
EOF
```

---

## Upload to HDFS

```bash id="e8"
hdfs dfs -mkdir -p /data/diabetes/input
hdfs dfs -put diabetes.csv /data/diabetes/input/
```

---

# 📊 6. Load Data in Spark (DataFrame)

```bash id="e9"
docker exec -it spark-master bash
python3 -m pip install --upgrade pip setuptools wheel
pip install pandas numpy
/spark/bin/pyspark
```

---

## Load CSV

```python id="s1"
df = spark.read.option("header","true").option("inferSchema","true").csv("hdfs://namenode:9000/data/diabetes/input/diabetes.csv")

df.show()
```

---

# 🧹 7. Data Cleaning

## Check nulls

```python id="s2"
from pyspark.sql.functions import *

df.select([count(when(col(c).isNull(), c)).alias(c) for c in df.columns]).show()
```

---

## Replace zero values (important in medical dataset)

```python id="s3"
df = df.replace(0, None, subset=["Glucose","BloodPressure","BMI"])
df = df.na.fill({"Glucose":120,"BloodPressure":70,"BMI":30})
```

---

# 📈 8. Descriptive Statistics

## Summary

```python id="s4"
df.describe().show()
```

---

## Mean

```python id="s5"
df.select(avg("Glucose")).show()
```

---

## Variance

```python id="s6"
df.select(variance("BMI")).show()
```

---

# 📊 9. Visualization (Histograms & Boxplots)

Spark does not plot directly → convert to Pandas

---

## Convert to Pandas

```python id="s7"
pdf = df.toPandas()
```

---

## Histogram

```python id="s8"
import matplotlib.pyplot as plt

pdf["Glucose"].hist(bins=10)
plt.title("Glucose Distribution")
plt.show()
```

---

## Boxplot

```python id="s9"
import seaborn as sns

sns.boxplot(x=pdf["BMI"])
plt.title("BMI Boxplot")
plt.show()
```

---

# 🔥 10. Correlation Analysis

```python id="s10"
df.stat.corr("Glucose","BMI")
```

---

## Correlation Matrix (Pandas)

```python id="s11"
import seaborn as sns
import matplotlib.pyplot as plt

corr = pdf.corr()

plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
```

---

# 🧠 11. Feature Analysis

## Important features:

- Glucose
- BMI
- Age
- Insulin

```python id="s12"
df.groupBy("Outcome").avg("Glucose","BMI").show()
```

---

# 🤖 12. Machine Learning – Logistic Regression

## Import ML library

```python id="s13"
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import LogisticRegression
```

---

## Prepare features

```python id="s14"
feature_cols = ["Pregnancies","Glucose","BloodPressure","BMI","Age"]

assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")

data = assembler.transform(df).select("features","Outcome")
```

---

## Train/Test Split

```python id="s15"
train, test = data.randomSplit([0.7,0.3])
```

---

## Train Model

```python id="s16"
lr = LogisticRegression(labelCol="Outcome")
model = lr.fit(train)
```

---

## Predictions

```python id="s17"
predictions = model.transform(test)
predictions.show()
```

---

## Accuracy

```python id="s18"
from pyspark.ml.evaluation import BinaryClassificationEvaluator

evaluator = BinaryClassificationEvaluator(labelCol="Outcome")
accuracy = evaluator.evaluate(predictions)

print("Accuracy:", accuracy)
```

---

# 📊 13. Data Flow Diagram

```text id="flow9"
CSV Dataset
    ↓
Spark DataFrame
    ↓
Cleaning & Preprocessing
    ↓
EDA (Stats + Visualization)
    ↓
Correlation Analysis
    ↓
Feature Engineering
    ↓
Logistic Regression Model
    ↓
Prediction + Evaluation
```

---

# 🐳 14. Docker Commands Summary

| Task          | Command                         |
| ------------- | ------------------------------- |
| Start cluster | `docker-compose up -d`          |
| Spark shell   | `/spark/bin/spark-shell`        |
| PySpark       | `/pyspark`                      |
| Enter HDFS    | `docker exec -it namenode bash` |
| Upload file   | `hdfs dfs -put`                 |

---

# 🎯 Final Outcome

After this experiment, you will understand:

✔ Real-world dataset EDA
✔ Data cleaning in distributed systems
✔ Statistical analysis in Spark
✔ Correlation + heatmaps
✔ End-to-end ML pipeline
✔ Logistic Regression model
