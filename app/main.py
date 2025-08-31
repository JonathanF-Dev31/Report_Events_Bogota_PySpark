from pyspark.sql import SparkSession
from etl import load_data, transform_data
from plots import create_graph_districts, create_graph_months

def main():
    spark = SparkSession.builder \
        .appName("Events Bogotá") \
        .getOrCreate()

    df = load_data(spark, "data/Events_Bogota.csv")

    events_x_district_pd, events_x_month_pd = transform_data(df)

    create_graph_districts(events_x_district_pd)
    create_graph_months(events_x_month_pd)

    spark.stop()

if __name__ == "__main__":
    main()
