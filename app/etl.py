from pyspark.sql.functions import to_date, month, date_format

def load_data(spark, path):
    return spark.read.format("csv") \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .load(path)

def transform_data(df):
    # Agrupación por localidad
    events_x_district = df.groupBy("Localidad").count().orderBy("count", ascending=False)
    events_x_district_pd = events_x_district.toPandas()

    # Transformaciones de fecha
    df = df.withColumn("Fecha", to_date("Fecha", "yyyy-MM-dd"))
    df = df.withColumn("Mes_num", month("Fecha")) \
           .withColumn("Mes_nombre", date_format("Fecha", "MMMM"))

    # Agrupación por mes
    events_x_month = df.groupBy("Mes_num", "Mes_nombre").count().orderBy("Mes_num")
    events_x_month_pd = events_x_month.toPandas().sort_values("Mes_num")

    return events_x_district_pd, events_x_month_pd
