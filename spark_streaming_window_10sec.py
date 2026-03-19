from pyspark.sql import SparkSession 
from pyspark.sql.functions import (
    col , window ,avg , count , current_timestamp
)

# Initialize Spark session
spark = SparkSession.builder\
    .appName("Bank_Streaming_Window_Analysis")\
    .getOrCreate()


spark.sparkContext.setLogLevel("WARN")


# Streaming input Path 

stream_input_path = "file:///home/ankur_bhatt/banking_distributed_ml/stream_input"
checkpoint = "file:///home/ankur_bhatt/banking_distributed_ml/stream_checkpoint_window_10sec"

from pyspark.sql.types import (
    StructType , StructField , IntegerType , StringType
)


schema = StructType([
    StructField("age", IntegerType(), True),
    StructField("job", StringType(), True),
    StructField("marital", StringType(), True),
    StructField("education", StringType(), True),
    StructField("default", StringType(), True),
    StructField("balance", IntegerType(), True),
    StructField("housing", StringType(), True),
    StructField("loan", StringType(), True),
    StructField("contact", StringType(), True),
    StructField("day", IntegerType(), True),
    StructField("month", StringType(), True),
    StructField("duration", IntegerType(), True),
    StructField("campaign", IntegerType(), True),
    StructField("pdays", IntegerType(), True),
    StructField("previous", IntegerType(), True),
    StructField("poutcome", StringType(), True),
    StructField("y", StringType(), True)
])



# read streaming data

stream_df = spark.readStream.schema(schema)\
    .option("header",True)\
    .option("maxFilesPerTrigger",1) \
        .csv(stream_input_path)


# Add a timestamp column to the DataFrame
stream_df = stream_df.withColumn("event_time", current_timestamp())


# Perform windowed aggregation : 10 second window 

window_agg = (
    stream_df.groupBy(
        window(col("event_time"), "10 seconds"),
        col("job")
    )\
    .agg(
        count("*").alias("transaction_count"),
        avg("balance").alias("avg_balance")
    )
)

query = window_agg.writeStream\
    .outputMode("complete")\
    .format("console")\
    .option("truncate", False)\
    .option("checkpointLocation", checkpoint)\
    .trigger(processingTime="2 seconds")\
    .start()

query.awaitTermination()
