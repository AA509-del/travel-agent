import requests
from langchain.tools import tool

@tool
def get_weather(city):
    """
    查询某个城市的天气
    Args:
        输入城市，例如：上海
    """
    url = "https://api.seniverse.com/v3/weather/now.json"
    params = {
        "location": city,
        "key": "Sn9O7a-Cj0YTrwjiS",
        "language": "zh-Hans",
        "unit": "c"
    }
    r = requests.get(url, params=params)
    data = r.json()
    result = data["results"][0]
    city = result["location"]["name"]
    weather_text = result["now"]["text"]
    temperature = result["now"]["temperature"]
    last_update = result["last_update"]
    return {
        "城市": city,
        "天气": weather_text,
        "温度": temperature,
        "更新时间": last_update.replace('T', ' ').split('+')[0]
    }


@tool
def recommend_attractions(city):
    """"
    推荐某个城市的旅游景点
    Args:
        输入城市，例如：上海
    """
    attractions = {
        "北京": "天安门、故宫、颐和园、八达岭长城、南锣鼓巷",
        "上海": "外滩、东方明珠、迪士尼、豫园、南京路",
        "杭州": "西湖、灵隐寺、千岛湖、龙井村",
        "广州": "广州塔、沙面、陈家祠、白云山"
    }
    return attractions.get(city, f"暂未收录{city}的景点")

@tool
def estimate_budget(city: str, days: int):
    """
    估算指定城市游玩N天的预算
    Args:
        城市，例如，输入：上海
        N天，例如，输入：明天
    """
    budget_dict = {
        "北京": 500,
        "上海": 600,
        "杭州": 450,
        "广州": 480
    }
    daily = budget_dict.get(city, 500)
    total = daily * days
    return f"{city}游玩{days}天，预计总消费：{total}元（日均{daily}元）"



tools=[get_weather,recommend_attractions,estimate_budget]