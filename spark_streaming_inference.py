from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, log1p, signum, abs as f_abs
from pyspark.ml import PipelineModel
from pyspark.sql.types import StringType, StructField, StructType, IntegerType

spark = SparkSession.builder.appName("bank_streaming_inference").getOrCreate()

# Paths
stream_input = "file:///home/ankur_bhatt/banking_distributed_ml/stream_input"
pipeline_path = "file:///home/ankur_bhatt/banking_distributed_ml/models/best_dt_pipeline_model"  

# 1) Load pipeline model (fitted indexers + assembler + best_dt)
pipeline_model = PipelineModel.load(pipeline_path)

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

# 2) Read streaming csv
stream_raw = spark.readStream \
    .option("header", "true") \
    .option("maxFilesPerTrigger", 1) \
    .schema(bank_schema) \
    .csv(stream_input )  # simulate streaming by processing one file at a time

# 3) Applying the SAME feature engineering transformations 

stream_fe = (
    stream_raw
    .withColumn("balance_slog", signum(col("balance")) * log1p(f_abs(col("balance"))))
    .withColumn("duration_log", log1p(col("duration")))
    .withColumn("campaign_log", log1p(col("campaign")))
    .withColumn("pdays_contacted", when(col("pdays") == -1, 0).otherwise(1))
    .withColumn("pdays_value", when(col("pdays") == -1, 0).otherwise(log1p(col("pdays"))))
    .withColumn("previous_contacted", when(col("previous") == 0, 0).otherwise(1))
    .withColumn("previous_log", log1p(col("previous")))

)

# 4) Run transform() using loaded pipeline model
#    This will run the fitted StringIndexers -> assembler -> decision tree predict
preds = pipeline_model.transform(stream_fe)

# 5) Select useful columns and human-friendly label 
from pyspark.sql.functions import expr
output = preds.select(
    "age", "job", "marital", "education", "balance", "duration",
    "prediction", "probability"
).withColumn("predicted_label", when(col("prediction") == 1.0, "yes").otherwise("no"))

# 6) Write to console sink
query = output.writeStream \
    .outputMode("append") \
    .format("console") \
    .option("truncate", False) \
    .option("checkpointLocation", "file:///home/ankur_bhatt/banking_distributed_ml/stream_checkpoint_predictions") \
    .start()

query.awaitTermination()
