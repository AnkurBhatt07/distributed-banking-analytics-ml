from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import avg

spark = SparkSession.builder \
    .appName("Bank_Streaming_Q1") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# ---------------- Schema ----------------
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
# stream_path = path to the directory where streaming CSV files will be placed
stream_path = "file:///home/ankur_bhatt/banking_distributed_ml/stream_input"
# checkpoint_path = path to the directory for storing checkpoint data
checkpoint_path = "file:///home/ankur_bhatt/banking_distributed_ml/stream_checkpoint"
# output_base = base path to store output CSV files for each batch
# output_base = "file:///home/ankur_bhatt/banking_distributed_ml/stream_output"

# ---------------- Read Stream ----------------
stream_df = spark.readStream \
    .schema(bank_schema) \
    .option("header", "true") \
    .csv(stream_path)

# ---------------- Aggregation ----------------
job_agg_df = stream_df.groupBy("job").agg(
    avg("balance").alias("avg_balance"),
    avg("duration").alias("avg_duration")
)

# write to console 

query = job_agg_df.writeStream.outputMode("complete").format("console").option("truncate","false").option("checkpointLocation", checkpoint_path).trigger(processingTime = "2 seconds").start()

query.awaitTermination()
