from turtle import title
from twilio.rest import Client
import requests

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

STOCK_API_KEY = "YOUR STOCK API KEY"
NEWS_API_KEY = "YOUR NEWS API KEY"
TWILLIO_SID = "YOUR TWILLIO SID"
TWILLIO_AUTH_TOKEN = "YOUR TWILLIO AUTH TOKEN"  #refer to https://www.twilio.com/ for more details on how to get these credentials 


#Get yesterday's closing stock price.
stock_parameter = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API_KEY
}
response = requests.get(STOCK_ENDPOINT,params = stock_parameter)
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]
yesterdays_data = data_list[0]
yesterdays_closing_stock = yesterdays_data["4. close"]
print(yesterdays_closing_stock)

#Get the day before yesterday's closing stock price
day_before_yesterday_data = data_list[1]
day_before_yesterday_closing_stock = day_before_yesterday_data["4. close"]
print(day_before_yesterday_closing_stock)

#Find the positive difference between 1 and 2. 
difference = abs(float(yesterdays_closing_stock) - float(day_before_yesterday_closing_stock))
print(difference)


#Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.
percent_diff = (difference / float(yesterdays_closing_stock)) * 100
print(percent_diff)

news_params = {
    "apiKey" : NEWS_API_KEY,
    "qInTitle" : COMPANY_NAME
}
news_response = requests.get(NEWS_ENDPOINT, params = news_params)
print(news_response.json())
articles = news_response.json()["articles"]

three_articles = articles[:3] 
print(three_articles)

article_messages = [
    f"Headline: {article['title']}\nBrief: {article['description']}"
    for article in three_articles
]
client =Client(TWILLIO_SID,TWILLIO_AUTH_TOKEN)

#Send each article as a separate message via Twilio. 
for article in article_messages:
    message = client.messages.create(
        body=article,
        from_="YOUR TWILLIO NUMBER",
        to="YOUR PHONE NUMBER"
    )
    print(message.sid)

