import vk_api
from datetime import datetime
import pandas as pd

vk_session = vk_api.VkApi('phone', 'password')
vk_session.auth()

vk = vk_session.get_api()

posts = vk.wall.get(domain='digman_art', count=500)

data = []
last_date = None
for post in posts['items']:
    date_obj = datetime.fromtimestamp(post['date'])
    post_date = date_obj.strftime('%d/%m/%Y')
    likes = post['likes']['count']
    views = post['views']['count'] if 'views' in post else 0
    comments = post['comments']['count']
    reposts = post['reposts']['count']

    hour = date_obj.hour

    if 6 <= hour < 12:
        time_of_day = "morning"
    elif 12 <= hour < 18:
        time_of_day = "day"
    elif 18 <= hour < 24:
        time_of_day = "evening"
    else:
        time_of_day = "night"

    day_of_week = date_obj.strftime('%A')

    gap_days = (last_date - date_obj).days if last_date else 0
    last_date = date_obj

    if gap_days == 0:
        gap_category = 0
    elif 1 <= gap_days <= 50:
        gap_category = "1-50"
    elif 10 < gap_days <= 100:
        gap_category = "50-100"
    elif 100 < gap_days <= 150:
        gap_category = "50-150"
    elif 150 < gap_days <= 200:
        gap_category = "150-200"
    else:
        gap_category = "200+"

    data.append({
        "Date": post_date,
        "Likes": likes,
        "Hour": hour,
        "Views": views,
        "Comments": comments,
        "Reposts": reposts,
        "TimeOfDay": time_of_day,
        "DayOfWeek": day_of_week,
        "GapDays": gap_days,
        "GapCategory": gap_category
    })

df = pd.DataFrame(data)
df.to_csv("data.csv", index=False)