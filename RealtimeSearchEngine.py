import requests
from textwrap import shorten
from dotenv import dotenv_values

env = dotenv_values(".env")
SERP_API_KEY = env.get("SerpAPIKey")

def _clean(text: str) -> str:
    return " ".join((text or "").split())

def RealtimeSearchEngine(query: str, *, results=5, past="w", news_only=True) -> str:
    """
    Return short news-style blurbs (no links) for the given query.

    Args:
        query: your search query (e.g., "pharma outlook 2025")
        results: number of items (default 5)
        past: Google time window (qdr) - 'h' hour, 'd' day, 'w' week, 'm' month
        news_only: if True, use google_news; else use general google results

    Returns:
        A string with bullet-pointed briefs (no URLs).
    """
    engine = "google_news" if news_only else "google"
    url = "https://serpapi.com/search.json"
    params = {
        "engine": engine,
        "q": query,
        "api_key": SERP_API_KEY,
        "hl": "en",
        "num": max(1, min(results, 10)),
        
        "tbs": f"qdr:{past}" if past else None
    }
    
    params = {k: v for k, v in params.items() if v is not None}

    try:
        r = requests.get(url, params=params, timeout=10)
        data = r.json()

        if "error" in data:
            return f"SerpAPI error: {data['error']}"

     
        items = []
        if engine == "google_news":
            items = data.get("news_results", [])
        if not items:
            items = data.get("organic_results", [])

        if not items:
            return "No recent items found."

        briefs = []
        for it in items[:results]:
            title = _clean(it.get("title", "Untitled"))
           
            snippet = _clean(
                it.get("snippet")
                or it.get("content")
                or it.get("description")
                or ""
            )
            
            line = f"{shorten(title, width=110, placeholder='…')}"
            if snippet:
                line += f" — {shorten(snippet, width=220, placeholder='…')}"
            
            src = (it.get("source") or {}).get("name") if isinstance(it.get("source"), dict) else it.get("source")
            date = it.get("date") or it.get("published_time")
            meta_bits = [b for b in [src, date] if b]
            if meta_bits:
                line += "  (" + " • ".join(_clean(b) for b in meta_bits) + ")"
            briefs.append(line)

        return "\n\n".join(briefs)

    except Exception as e:
        return f"RealtimeSearchEngine error: {e}"
