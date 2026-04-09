import requests

API_KEY = "ae0c2d8caa1d4e83818fa4b0291f4115"


def get_finance_news():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "category": "business",
        "country": "in",
        "apiKey": API_KEY,
    }

    response = requests.get(url, params=params)
    articles = response.json()["articles"]

    news_list = []

    for article in articles[:5]:
        news_list.append(
            {
                "title": article["title"],
                "url": article["url"],
            }
        )

    return news_list