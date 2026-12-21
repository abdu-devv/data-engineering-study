from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession  

spark = (
    SparkSession.builder.appName("DeltaStudy") # type: ignore
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
    .config("spark.jars.packages", "io.delta:delta-spark_2.12:3.2.0")
    .getOrCreate()
)
# Creating DataFrame
data = [(1, "Иван", "Москва"), (2, "Анна", "Казань")]
df = spark.createDataFrame(data, ["id", "name", "city"])

# Saving locally  
df.write.format("delta").mode("overwrite").save("./users_delta")

print("Table succesfully saved!")
spark.stop()


