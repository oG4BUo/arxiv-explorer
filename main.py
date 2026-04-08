import feedparser
from deep_translator import GoogleTranslator
import datetime

# 1. 翻訳マシンの準備
translator = GoogleTranslator(source="en", target="ja")
categories = ['ai', 'astro-ph', 'math', 'cs.AI', 'cs.LG']
now_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')

print(f"🚀 翻訳エンジン起動中... ({now_str})")

# 2. 実行部分
with open("paper_log.txt", "a", encoding="utf-8") as f:
    f.write(f"\n{'='*60}\n 🌍 翻訳版・論文レポート ({now_str})\n{'='*60}\n")

    for cat in categories:
        print(f"--- カテゴリ【{cat}】を翻訳中... ---")
        url = f'http://export.arxiv.org/api/query?search_query=all:{cat}&start=0&max_results=3&sortBy=submittedDate&sortOrder=descending'
        d = feedparser.parse(url)
        
        f.write(f"\n📂 CATEGORY: {cat.upper()}\n")

        for entry in d.entries:
            try:
                # タイトルの翻訳
                title_jp = translator.translate(entry.title)
                
                # 要約を少しだけ整理して翻訳
                clean_summary = entry.summary.replace('\n', ' ')
                summary_jp = translator.translate(clean_summary[:300]) # 300文字に制限
                
                # 3行風に形を整える
                formatted_result = f"【題名】{title_jp}\n【要約】{summary_jp}..."
                
            except Exception as e:
                formatted_result = f"翻訳エラーが発生しました: {e}"

            print(f"  └─ 完了: {entry.title[:30]}...")
            
            f.write(f"{formatted_result}\n")
            f.write(f"【URL 】{entry.link}\n")
            f.write(f"{'-'*40}\n")

print(f"\n✅ すべての処理が完了しました！Streamlitを確認してください。")