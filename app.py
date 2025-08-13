from flask import Flask, render_template, request, redirect, url_for
import feedparser

app = Flask(__name__)

# Example feeds by topic
TOPIC_FEEDS = {
    "World": ["http://feeds.bbci.co.uk/news/world/rss.xml"],
    "India": ["https://timesofindia.indiatimes.com/rssfeeds/-2128936835.cms"],
    "Technology": ["https://www.theverge.com/rss/index.xml"],
    "Sports": ["http://feeds.bbci.co.uk/sport/rss.xml"]
}

@app.route("/")
def index():
    topic = request.args.get("topic", "World")
    feeds = TOPIC_FEEDS.get(topic, [])
    articles = []
    for url in feeds:
        parsed_feed = feedparser.parse(url)
        for entry in parsed_feed.entries[:5]:
            articles.append({
                "title": entry.title,
                "link": entry.link,
                "summary": entry.get("summary", "")[:200] + "..."
            })
    return render_template("index.html", topics=TOPIC_FEEDS.keys(), articles=articles, selected_topic=topic)

if __name__ == "__main__":
    app.run(debug=True)
