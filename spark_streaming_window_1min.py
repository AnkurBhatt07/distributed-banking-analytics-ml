from pyspark.sql import SparkSession
from pyspark.sql.functions import col, window, avg, count, current_timestamp
from pyspark.sql.types import *

spark = SparkSession.builder \
    .appName("bank_streaming_window_1min") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

stream_input = "file:///home/ankur_bhatt/banking_distributed_ml/stream_input"
checkpoint = "file:///home/ankur_bhatt/banking_distributed_ml/stream_checkpoint_window_1min"

bank_schema = StructType([
    StructField("age", IntegerType()),
    StructField("job", StringType()),
    StructField("marital", StringType()),
    StructField("education", StringType()),
    StructField("default", StringType()),
    StructField("balance", IntegerType()),
    StructField("housing", StringType()),
    StructField("loan", StringType()),
    StructField("contact", StringType()),
    StructField("day", IntegerType()),
    StructField("month", StringType()),
    StructField("duration", IntegerType()),
    StructField("campaign", IntegerType()),
    StructField("pdays", IntegerType()),
    StructField("previous", IntegerType()),
    StructField("poutcome", StringType()),
    StructField("y", StringType())
])

stream_df = spark.readStream \
    .schema(bank_schema) \
    .option("header", "true") \
    .option("maxFilesPerTrigger", 1) \
    .csv(stream_input)

stream_df = stream_df.withColumn("event_time", current_timestamp())

# 1-minute window aggregation
window_agg = stream_df \
    .groupBy(
        window(col("event_time"), "1 minute"),
        col("job")
    ) \
    .agg(
        avg("balance").alias("avg_balance"),
        # avg("duration").alias("avg_duration"),
        count("*").alias("transaction_count")
    )

query = window_agg.writeStream \
    .outputMode("complete") \
    .format("console") \
    .option("truncate", False) \
    .option("checkpointLocation", checkpoint) \
    .trigger(processingTime="2 seconds") \
    .start()

query.awaitTermination()
