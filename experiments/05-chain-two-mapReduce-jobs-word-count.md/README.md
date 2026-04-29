# 🚀 Experiment 5: Chain Two MapReduce Jobs – Word Count + Sort by Frequency

This experiment demonstrates how to:

- Execute **two chained MapReduce jobs**
- First job: Perform **Word Count**
- Second job: **Sort words by frequency (descending order)**
- Understand multi-stage Hadoop processing pipelines

📦 Based on:
👉 [https://github.com/anburocky3/big-data-workshop](https://github.com/anburocky3/big-data-workshop)

---

# 🐳 1. Start Big Data Ecosystem

```bash id="c1"
docker-compose up -d
```

---

# 🧪 2. Verify Hadoop Containers

```bash id="c2"
docker ps
```

Ensure:

- namenode
- datanode
- resourcemanager
- nodemanager

---

# 🖥️ 3. Enter Hadoop Container

```bash id="c3"
docker exec -it namenode bash
```

---

# 📁 4. Create Input File

```bash id="c4"
echo "hadoop mapreduce hadoop bigdata hadoop spark mapreduce" > input.txt
```

---

## Upload to HDFS

```bash id="c5"
hdfs dfs -mkdir -p /data/cyberdude/input
hdfs dfs -put input.txt /data/cyberdude/input/
```

---

## Verify

```bash id="c6"
hdfs dfs -cat /data/cyberdude/input/input.txt
```

---

# ⚙️ JOB 1: Word Count MapReduce

We use built-in Hadoop example.

---

## Run Word Count

```bash id="c7"
hadoop jar /opt/hadoop/share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount \
/data/cyberdude/input \
/data/cyberdude/output_wc
```

---

## Check Output

```bash id="c8"
hdfs dfs -cat /data/cyberdude/output_wc/part-r-00000
```

### Example Output:

```text id="wc_out"
hadoop      3
mapreduce   2
bigdata     1
spark       1
```

---

# 🔁 JOB 2: Sort Words by Frequency

Now we **reverse key-value logic**:

- Input: (word, count)
- Output: sorted by frequency

---

## Step 1: Create Sort Program

```bash id="c9"
cat > SortByFrequency.java <<'EOF'
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

import java.io.IOException;

public class SortByFrequency {

    public static class Map extends Mapper<Object, Text, IntWritable, Text> {

        private Text word = new Text();
        private IntWritable count = new IntWritable();

        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {

            String[] parts = value.toString().split("\\t");
            if (parts.length == 2) {
                word.set(parts[0]);
                count.set(Integer.parseInt(parts[1]));

                // reverse key-value for sorting
                context.write(count, word);
            }
        }
    }

    public static class Reduce extends Reducer<IntWritable, Text, Text, IntWritable> {

        public void reduce(IntWritable key, Iterable<Text> values, Context context)
                throws IOException, InterruptedException {

            for (Text val : values) {
                context.write(val, key);
            }
        }
    }

    public static void main(String[] args) throws Exception {

        Configuration conf = new Configuration();
        Job job = Job.getInstance(conf, "sort by frequency");

        job.setJarByClass(SortByFrequency.class);

        job.setMapperClass(Map.class);
        job.setReducerClass(Reduce.class);

        job.setMapOutputKeyClass(IntWritable.class);
        job.setMapOutputValueClass(Text.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
EOF
```

---

# ⚙️ Step 2: Compile

```bash id="c10"
javac -classpath $(hadoop classpath) -d . SortByFrequency.java
```

---

# 📦 Step 3: Create JAR

```bash id="c11"
jar -cvf SortByFrequency.jar *.class
```

---

# 🚀 Step 4: Run Second MapReduce Job

Use output of Job 1 as input for Job 2:

```bash id="c12"
hadoop jar SortByFrequency.jar SortByFrequency \
/data/cyberdude/output_wc \
/data/cyberdude/output_sorted
```

---

# 📊 Step 5: View Final Output

```bash id="c13"
hdfs dfs -cat /data/cyberdude/output_sorted/part-r-00000
```

---

## 🧾 Expected Output

```text id="final_out"
hadoop      3
mapreduce   2
spark       1
bigdata     1
```

---

# 🧠 6. Concept Explanation

## 🔹 Job 1: Word Count

Input → words
Output → (word, frequency)

## 🔹 Job 2: Sorting

Input → (word, frequency)
Transformation → swap key-value
Output → sorted by frequency

---

# 🔗 7. Chain Execution Flow

```text id="flow"
Input File
   ↓
Job 1: Word Count
   ↓
Intermediate Output (HDFS)
   ↓
Job 2: Sort by Frequency
   ↓
Final Sorted Output
```

---

# 🐳 8. Docker Commands Summary

| Task          | Command                         |
| ------------- | ------------------------------- |
| Start cluster | `docker-compose up -d`          |
| Enter Hadoop  | `docker exec -it namenode bash` |
| Upload file   | `hdfs dfs -put`                 |
| Run job       | `hadoop jar`                    |
| View output   | `hdfs dfs -cat`                 |

---

# 🎯 Final Outcome

After completing this experiment, you will understand:

✔ Multi-stage MapReduce pipelines
✔ Data transformation between jobs
✔ Key-value inversion technique
✔ Distributed sorting in Hadoop
✔ Real-world batch processing workflows
