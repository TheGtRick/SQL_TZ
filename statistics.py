import pandas as pd
import sqlite3

df = pd.read_csv("data.csv")
conn = sqlite3.connect(":memory:")
df.to_sql("posts", conn, index=False)

queries = {
    "TimeOfDay": """
        SELECT TimeOfDay AS Category, AVG(Likes) AS avg_likes
        FROM posts GROUP BY TimeOfDay ORDER BY avg_likes DESC;
    """,
    "DayOfWeek": """
        SELECT DayOfWeek AS Category, AVG(Likes) AS avg_likes
        FROM posts GROUP BY DayOfWeek ORDER BY avg_likes DESC;
    """,
    "GapCategory": """
        SELECT GapCategory AS Category, AVG(Likes) AS avg_likes
        FROM posts WHERE GapCategory IS NOT NULL
        GROUP BY GapCategory ORDER BY avg_likes DESC;
    """
}

stats_list = []

for name, query in queries.items():
    df_query = pd.read_sql_query(query, conn)
    
    mean_val = df_query['avg_likes'].mean()
    std_val = df_query['avg_likes'].std()
    coef_var = (std_val / mean_val) * 100

    print(f"--- {name} ---")
    print(df_query)
    print(f"Mean: {mean_val:.2f}")
    print(f"Std Dev: {std_val:.2f}")
    print(f"Coef of Variation: {coef_var:.2f}%\n")
    
    stats_list.append({
        "CategoryType": name,
        "MeanLikes": mean_val,
        "StdDevLikes": std_val,
        "CoefVariationPercent": coef_var
    })

stats_df = pd.DataFrame(stats_list)

stats_df.to_csv("stats_summary.csv", index=False)