## **Prerequisites**

Before you begin, ensure you have the following installed:

- **Docker**: [Install Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)

- IMPORTANT:
  **\*\***- Enable the "Expose daemon on tcp://localhost:2375 without TLS" option if you're using Docker Desktop for compatibility.**\*\***

![image](https://github.com/user-attachments/assets/398451cd-46bb-4ba8-876f-9e85f8c0d632)

- **Git**: [Download Git](https://git-scm.com/downloads/win)
  - Git is used to download the required files from a repository.

  Create a newfolder and open it in terminal or go inside it using CD Command

![image](https://github.com/user-attachments/assets/28602a4b-52e2-4265-bfb5-a08301fda7b8)

## **Step 1: Clone the Repository**

First, clone the GitHub repository that contains the necessary Docker setup files.

```bash
git clone https://github.com/anburocky3/big-data-workshop.git
```

[or Directly download zip from my repo](https://github.com/anburocky3/big-data-workshop)

Navigate to the directory:

```bash
cd big-data-workshop
```

![image](https://github.com/user-attachments/assets/e4d6a8ab-3f36-424a-bf13-9402bc1c13a2)

if downloaded zip than `cd big-data-workshop-main`

## **Step 2: Start the Cluster**

Use Docker Compose to start the containers in the background.

```bash
docker-compose up -d
```

This command will launch the Hadoop, Spark, and Hive containers.

![image](https://github.com/user-attachments/assets/8dc3ec44-84af-40f2-8056-92e5f3449919)

## **Step 3: Verify Running Containers**

To check if the containers are running, use the following command:

```bash
docker ps
```

![image](https://github.com/user-attachments/assets/f6897172-d14f-462a-95dd-ba46401b5dd7)

## **Step 4: Stop and Remove Containers**

When you are done, stop and remove the containers with:

```bash
docker-compose down
```

![image](https://github.com/user-attachments/assets/fd1f2298-7d65-4055-a929-12de4d01c428)

### Step 5: Access the NameNode container

Enter the NameNode container to interact with Hadoop:

```bash
docker exec -it namenode bash
```

## ** -it refers to (interactive terminal)**

## **Running Hadoop Code**

To View NameNode UI Visit: [http://localhost:9870/](http://localhost:9870/)

![image](https://github.com/user-attachments/assets/c4f708cb-7976-49f8-ba79-8b985bcd6a10)

To View Resource Manager UI Visit [http://localhost:8088/](http://localhost:8088/)

![image](https://github.com/user-attachments/assets/a65f2495-293e-440c-8366-9e1bed605b29)
