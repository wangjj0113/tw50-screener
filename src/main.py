# src/main.py
from pathlib import Path
import pandas as pd
import datetime as dt
import yfinance as yf

DOCS = Path("docs")
DOCS.mkdir(parents=True, exist_ok=True)

def fetch_sample():
    df = yf.download("0050.TW", period="1mo", interval="1d", auto_adjust=True)
    df.index = df.index.tz_localize(None)
    return df.tail(10).reset_index().rename(columns={"Date": "日期", "Open":"開", "High":"高", "Low":"低", "Close":"收", "Volume":"量"})

def render_html(df: pd.DataFrame):
    now = dt.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    style = """
    body{font-family:sans-serif;max-width:1000px;margin:40px auto}
    table{border-collapse:collapse} td,th{border:1px solid #ddd;padding:6px}
    """
    html = f"""<!doctype html><html lang="zh-Hant">
    <head><meta charset="utf-8"><title>TW50 Screener</title>
    <style>{style}</style></head>
    <body>
    <h1>TW50 Screener（示範版）</h1>
    <p>更新時間：{now}</p>
    {df.to_html(index=False)}
    <p>※ 目前示範抓 0050.TW 價格；之後可擴充為成分股 + 指標 + 籌碼。</p>
    </body></html>"""
    (DOCS/"index.html").write_text(html, encoding="utf-8")

if __name__ == "__main__":
    data = fetch_sample()
    render_html(data)
