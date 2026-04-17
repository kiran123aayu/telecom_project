import warnings
warnings.filterwarnings("ignore")

from pyspark.sql import SparkSession

#create sparksession
spark=SparkSession.builder.appName("rdd example").getOrCreate()

#get sparkcontext
sc=spark.sparkContext

rdd1 = sc.parallelize([1,3,2,6,8,4])
rdd2= sc.parallelize([3 ,9,8,65,4])

print(rdd1.collect())
print(rdd2.collect())

print(rdd1.union(rdd2).collect())


print(rdd1.max())