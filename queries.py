import pandas as pd
import sqlite3

df = pd.read_csv("data.csv")

conn = sqlite3.connect(":memory:")

df.to_sql("posts", conn, index=False)

query = "SELECT TimeOfDay, AVG(Likes) AS avg_likes FROM posts GROUP BY TimeOfDay ORDER BY avg_likes DESC;"
results = pd.read_sql_query(query, conn)
print(results)
results.to_csv('TimeOfDayData.csv', index=False)

query = "SELECT DayOfWeek, AVG(Likes) AS avg_likes FROM posts GROUP BY DayOfWeek ORDER BY avg_likes DESC;"
results = pd.read_sql_query(query, conn)
print(results)
results.to_csv('DayOfWeekData.csv', index=False)

query = "SELECT GapCategory, AVG(Likes) AS avg_likes FROM posts GROUP BY GapCategory ORDER BY avg_likes DESC;"
results = pd.read_sql_query(query, conn)
print(results)
results.to_csv('GapBetweenData.csv', index=False)