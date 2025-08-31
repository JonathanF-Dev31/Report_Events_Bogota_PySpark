# Events Analysis in Bogotá with PySpark

# Running with Docker and VS Code Dev Containers
This project is configured to run inside a **Dev Container** in VS Code using Docker.  

Steps:
1. Install **Docker Desktop** and make sure it is running.  
2. Install the **Dev Containers extension** in VS Code.  
3. Open this repository in VS Code.  
4. When prompted, select **"Reopen in Container"**.  
   Alternatively, you can press `F1` → search for **"Reopen in Container"**.  
5. The container will install all required dependencies automatically.  

Once the container is ready, you can execute the project with:
```bash
python app/main.py
```
# 1. Introduction to PySpark

**PySpark** is the Python API for Apache Spark, an open-source distributed computing system.
It allows developers and data engineers to process large-scale datasets in parallel, using both cluster environments and single-node local execution.

Key benefits of PySpark:

- Scalable and distributed data processing.

- Compatible with Python DataFrames and SQL-like operations.

- Integration with machine learning libraries and big data tools.

# 2. Project Overview

The goal of this project is to analyze event data from Bogotá using **PySpark**.
Specifically, we focus on two dimensions:

- Number of events per district (Localidad)

- Number of events per month

### Objectives

- Learn how to use PySpark for data extraction, transformation, and aggregation.

- Create visualizations that help understand the distribution of events.

- Provide insights into how events are distributed across Bogotá and throughout the year.

# 3. Results
## Events by District in Bogotá

![Results of Events by Distrct](/results/events_by_district.png)

### Description:
This graph shows the total number of events per district ("Localidad") in Bogotá.
It reveals that **Teusaquillo** and **Chapinero** are the districts with the highest number of events, while others such as **Kennedy** and **Rafael Uribe Urib**e** have very few.

### Conclusion:
Events tend to be concentrated in central and cultural areas of Bogotá, while peripheral districts have lower activity.

## Events by Month in Bogotá

![Results of Events by Month](/results/events_by_month.png)

### Description:
This graph shows the number of events grouped by month.
We can observe that **March** and **September** have the highest activity, while **January** has the lowest.

### Conclusion:
Events in Bogotá are not evenly distributed throughout the year. Peaks in March and September may be related to cultural or seasonal factors, whereas January shows a decline, possibly due to holidays.

## 4. Files in the Project

- etl.py: Handles data extraction and transformation using PySpark.

- plots.py: Contains plotting functions with Matplotlib.

- main.py: Orchestrates the ETL process and generates the graphs.

- data/Events_Bogota.csv: Dataset used for the analysis.

- requirements.txt: Python dependencies.

- .devcontainer/: Configuration for running inside a VS Code Dev Container.