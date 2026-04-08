import streamlit as st
import feedparser
from deep_translator import GoogleTranslator

# 1. ページ設定
st.set_page_config(page_title="arXiv 分野別エクスプローラー", layout="wide")
translator = GoogleTranslator(source="en", target="ja")

st.title("📚 arXiv 分野別エクスプローラー")

# --- 2. 状態の管理 ---
if "search_word" not in st.session_state:
    st.session_state.search_word = ""

# --- 3. 分野別タグ（Discord風・分野名表示） ---
st.write("注目の分野：")
# 「表示名」と「検索用コード」をペアにします
categories = {
    "🤖 AI・機械学習": "cs.AI",
    "🎮 ゲーム・CG": "cs.GR",
    "📱 アプリ・UI": "cs.HC",
    "🚀 宇宙物理": "astro-ph",
    "🔐 セキュリティ": "cs.CR",
    "📈 経済学": "econ.TH",
    "🧬 生物学": "q-bio"
}

# ボタンを横に並べる
tag_cols = st.columns(len(categories))
for i, (name, code) in enumerate(categories.items()):
    if tag_cols[i].button(name, use_container_width=True):
        # 表示名ではなく「検索用コード」を検索欄に入れる
        st.session_state.search_word = code
        st.rerun()

# --- 4. 検索欄 ---
input_query = st.text_input("検索キーワードまたは分野コード", value=st.session_state.search_word)

with st.sidebar:
    st.header("⚙️ 設定")
    items_per_page = st.slider("1ページの件数", 5, 50, 10)
    page_number = st.number_input("ページ番号", min_value=1, value=1)
    search_triggered = st.button("🚀 検索開始", use_container_width=True)

# --- 5. 実行ロジック ---
if input_query:
    if search_triggered or st.session_state.search_word != "":
        # 分野コード(cs.AIなど)でもキーワードでも検索できるように "all:" を利用
        safe_query = input_query.replace(' ', '+')
        start_idx = (page_number - 1) * items_per_page
        
        with st.spinner(f"「{input_query}」に関連する論文を取得中..."):
            url = f'http://export.arxiv.org/api/query?search_query=all:{safe_query}&start={start_idx}&max_results={items_per_page}&sortBy=submittedDate&sortOrder=descending'
            d = feedparser.parse(url)
            
            if d.entries:
                    st.success(f"{input_query} の最新論文を表示します")
                    
                    for entry in d.entries:
                        # 区切り線を入れて見やすくする
                        st.divider()
                        
                        try:
                            # 翻訳処理
                            title_jp = translator.translate(entry.title)
                            summary_jp = translator.translate(entry.summary[:400].replace('\n', ' '))
                            
                            # タイトルを大きく表示
                            st.subheader(f"📄 {title_jp}")
                            # 元の英語タイトルと日付
                            st.caption(f"Original: {entry.title} | {entry.published}")
                            # 要約を最初から表示
                            st.write(summary_jp)
                            # リンクボタン
                            st.link_button("arXivで詳細を読む", entry.link)
                            
                        except Exception as e:
                            # 翻訳エラー時の保険
                            st.subheader(f"📄 {entry.title}")
                            st.write(entry.summary)
                            st.link_button("arXivで詳細を読む", entry.link)