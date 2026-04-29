# 🚀 Experiment 4: Custom MapReduce Program – Vowel Count in a Text File

This experiment demonstrates how to:

- Write a **custom Hadoop MapReduce program**
- Count vowels (A, E, I, O, U) in a text file
- Execute job inside Docker-based Hadoop ecosystem
- Understand Mapper + Reducer logic in custom analytics

📦 Based on:
👉 [https://github.com/anburocky3/big-data-workshop](https://github.com/anburocky3/big-data-workshop)

---

# 🐳 1. Start Big Data Ecosystem (Docker)

## Step 1: Start containers

```bash id="d1start"
docker-compose up -d
```

---

## Step 2: Verify running containers

```bash id="d2ps"
docker ps
```

Ensure:

- namenode
- datanode
- resourcemanager
- nodemanager

---

## Step 3: Enter Hadoop container

```bash id="d3exec"
docker exec -it namenode bash
```

---

# 📁 2. Prepare Input File

## Create sample text file

```bash id="d4file"
echo "Hadoop MapReduce is Amazing for Big Data Processing" > input-vowels.txt
```

---

## View file

```bash id="d5cat"
cat input-vowels.txt
```

---

## Upload to HDFS

```bash id="d6hdfs"
hdfs dfs -mkdir -p /data/cyberdude/input/vowel
hdfs dfs -put input-vowels.txt /data/cyberdude/input/vowel/
```

---

## Verify upload

```bash id="d7ls"
hdfs dfs -ls /data/cyberdude/input/vowel/
```

---

## View HDFS content

```bash id="d8view"
hdfs dfs -cat /data/cyberdude/input/vowel/input-vowels.txt
```

---

# ⚙️ 3. Custom MapReduce Program – Vowel Count

We will count:

- A, E, I, O, U (case-insensitive)

---

## 📌 Mapper Logic

- Read each line
- Extract characters
- Emit (vowel, 1)

---

## 📌 Reducer Logic

- Sum all values for each vowel

---

# 💻 4. Create Java Program

## Create file

```bash id="d9java"
touch VowelCount.java
```

---

## 🧾 Paste Code

```java id="d10code"
cat > VowelCount.java <<'EOF'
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

public class VowelCount {

    public static class VowelMapper extends Mapper<Object, Text, Text, IntWritable> {

        private final static IntWritable one = new IntWritable(1);
        private Text vowel = new Text();

        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {

            String line = value.toString().toLowerCase();

            for (char c : line.toCharArray()) {
                if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') {
                    vowel.set(String.valueOf(c));
                    context.write(vowel, one);
                }
            }
        }
    }

    public static class VowelReducer extends Reducer<Text, IntWritable, Text, IntWritable> {

        private IntWritable result = new IntWritable();

        public void reduce(Text key, Iterable<IntWritable> values, Context context)
                throws IOException, InterruptedException {

            int sum = 0;
            for (IntWritable val : values) {
                sum += val.get();
            }

            result.set(sum);
            context.write(key, result);
        }
    }

    public static void main(String[] args) throws Exception {

        Configuration conf = new Configuration();
        Job job = Job.getInstance(conf, "vowel count");

        job.setJarByClass(VowelCount.class);

        job.setMapperClass(VowelMapper.class);
        job.setReducerClass(VowelReducer.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));

        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
EOF
```

> Verify if file has been created `ls -l VowelCount.java` or `cat VowelCount.java`

---

# ⚙️ 5. Compile Program

```bash id="d11compile"
javac -classpath $(hadoop classpath) -d . VowelCount.java
```

---

# 📦 6. Create JAR File

```bash id="d12jar"
jar -cvf VowelCount.jar *.class
```

---

# 🚀 7. Run MapReduce Job

```bash id="d13run"
hadoop jar VowelCount.jar VowelCount \
/data/cyberdude/input/vowel \
/data/cyberdude/output/vowel
```

---

# 📊 8. View Output

## List output

```bash id="d14lsout"
hdfs dfs -ls /data/cyberdude/output/vowel
```

---

## View result

```bash id="d15catout"
hdfs dfs -cat /data/cyberdude/output/vowel/part-r-00000
```

---

# 📌 9. Expected Output

```text id="d16out"
a       6
e       3
i       4
o       4
u       1
```

---

# 🧠 10. Output Analysis

### Input:

```
Hadoop MapReduce is Amazing for Big Data Processing
```

### Processing:

- Each character is scanned
- Vowels are extracted
- Each vowel emitted as (vowel, 1)
- Reducer sums occurrences

---

# 🔁 11. Re-run Experiment

If output exists:

```bash id="d17rm"
hdfs dfs -rm -r /data/cyberdude/output/vowel
```

Then rerun job.

---

# 🐳 12. Docker Commands Summary

| Task             | Command                                |
| ---------------- | -------------------------------------- |
| Start system     | `docker-compose up -d`                 |
| Enter Hadoop     | `docker exec -it namenode bash`        |
| Check containers | `docker ps`                            |
| Compile Java     | `javac -classpath $(hadoop classpath)` |
| Run job          | `hadoop jar VowelCount.jar`            |

---

# 🎯 Final Outcome

After completing this experiment, you will understand:

✔ How custom MapReduce programs work
✔ How Hadoop processes character-level data
✔ Mapper–Reducer design pattern
✔ Distributed computation flow
✔ Real-time text analytics concept

---
