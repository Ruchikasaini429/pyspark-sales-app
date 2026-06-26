import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

def main():
    # Initialize Spark Session
    spark = SparkSession.builder \
        .appName("SalesDataAnalysis") \
        .master("local[*]") \
        .getOrCreate()
    
    # Set log level to reduce noise in the console
    spark.sparkContext.setLogLevel("WARN")
    
    print("=== PySpark Application Started ===")
    
    # Path to the dataset
    input_path = "data/sales.csv"
    output_dir = "data/high_sales_products"
    
    # 1. Read CSV file into a DataFrame
    # inferSchema=True ensures 'sales' is treated as an integer/numeric type
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    print("\n--- Original Dataset ---")
    df.show()
    
    # 2. Sort all products by sales in descending order and display
    sorted_df = df.orderBy(col("sales").desc())
    print("\n--- Products Sorted by Sales (Descending) ---")
    sorted_df.show()
    
    # 3. Display the top 3 products with the highest sales values
    print("\n--- Top 3 Products with Highest Sales ---")
    top_3_df = sorted_df.limit(3)
    top_3_df.show()
    
    # 4. Filter products with sales greater than 80,000
    filtered_df = df.filter(col("sales") > 80000)
    print("\n--- Products with Sales > 80,000 ---")
    filtered_df.show()
    
    # 5. Save the output as a CSV file
    # .coalesce(1) forces Spark to output a single CSV file inside the directory
    print(f"Saving filtered results to: {output_dir}")
    filtered_df.coalesce(1).write.csv(output_dir, header=True, mode="overwrite")
    
    print("\n=== Application Completed Successfully ===")
    spark.stop()

if __name__ == "__main__":
    main()