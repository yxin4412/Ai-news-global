import json, re, hashlib
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
import feedparser

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "news.json"
FEEDS = [
 ("OpenAI","公司动态","https://openai.com/news/rss.xml"),
 ("Google DeepMind","公司动态","https://deepmind.google/blog/rss.xml"),
 ("Google Research","前沿技术","https://blog.research.google/feeds/posts/default"),
 ("Anthropic","公司动态","https://www.anthropic.com/news/rss.xml"),
 ("NVIDIA","公司动态","https://blogs.nvidia.com/feed/"),
 ("Microsoft AI","公司动态","https://blogs.microsoft.com/ai/feed/"),
 ("Meta AI","公司动态","https://ai.meta.com/blog/rss/"),
 ("Hugging Face","新产品","https://huggingface.co/blog/feed.xml"),
 ("TechCrunch AI","产业商业","https://techcrunch.com/category/artificial-intelligence/feed/"),
 ("MIT Technology Review","产业商业","https://www.technologyreview.com/feed/"),
 ("The Verge AI","新产品","https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"),
 ("arXiv AI","前沿技术","https://export.arxiv.org/rss/cs.AI"),
 ("arXiv Machine Learning","前沿技术","https://export.arxiv.org/rss/cs.LG"),
 ("arXiv Robotics","前沿技术","https://export.arxiv.org/rss/cs.RO"),
]
def clean(s): return re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",s or "")).strip()
def translate_zh(text):
    if not text:
        return ""
    try:
        import urllib.parse, urllib.request
        params = urllib.parse.urlencode({
            "client": "gtx",
            "sl": "auto",
            "tl": "zh-CN",
            "dt": "t",
            "q": text[:1500]
        })
        url = "https://translate.googleapis.com/translate_a/single?" + params
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode("utf-8"))
        return "".join(x[0] for x in data[0] if x and x[0]) or text
    except Exception:
        return text
def date_of(e):
    try:
        d=parsedate_to_datetime(e.get("published") or e.get("updated"))
        if d.tzinfo is None: d=d.replace(tzinfo=timezone.utc)
        return d.astimezone(timezone.utc).isoformat()
    except Exception: return datetime.now(timezone.utc).isoformat()
def score(title, summary, cat):
    t=(title+" "+summary).lower()
    words=["breakthrough","launch","release","new model","benchmark","robot","agent","chip","funding","发布","开源","突破","推出"]
    return min(5, 2+sum(w in t for w in words[:10])//2 + (1 if cat=="前沿技术" else 0))
items=[]; seen=set(); failures=[]
for source,cat,url in FEEDS:
    try:
        feed=feedparser.parse(url)
        if not feed.entries: failures.append(source)
        for e in feed.entries[:18]:
            link=e.get("link",""); title=clean(e.get("title","")); summary=clean(e.get("summary","") or e.get("description",""))
            if not link or not title: continue
            uid=hashlib.sha256((source+link).encode()).hexdigest()
            if uid in seen: continue
            seen.add(uid)
            items.append({"id":uid,"source":source,"category":cat,"title":title,"original_title":title,
"title_zh":translate_zh(title),
"summary_zh":translate_zh(summary[:650]),
                          "summary":summary[:650],"link":link,"published":date_of(e),
                          "score":score(title,summary,cat)})
    except Exception: failures.append(source)
items.sort(key=lambda x:(x["published"],x["score"]),reverse=True)
items=items[:180]
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps({"updated_at":datetime.now(timezone.utc).isoformat(),"items":items,
                           "failed_sources":failures},ensure_ascii=False,indent=2),encoding="utf-8")
print(f"Saved {len(items)} items; failed feeds: {failures}")
