
import streamlit as st
import openai
import re
import random
import os
import html
import streamlit.components.v1 as components

# 🔑 OpenAI APIキーを設定（環境変数から）
api_key = os.getenv("OPENAI_API_KEY")
client = openai.OpenAI(api_key=api_key)

# 🌐 ページ設定
st.set_page_config(
    page_title="PolyView AI",
    layout="centered",
    page_icon="⚖️"
)

# 💅 カスタムCSS
st.markdown("""
    <style>
        /* ベース設定 */
        body {
            background-color: #F8F9FA;
            font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif;
            color: #202124;
        }

        /* メインタイトル */
        .main-title {
            font-size: 3em;
            font-weight: 800;
            background: linear-gradient(135deg, #1A2980 0%, #26D0CE 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.1em;
            letter-spacing: -0.02em;
        }

        /* サブテキスト */
        .subtext {
            font-size: 1.1em;
            color: #5F6368;
            margin-bottom: 2.5em;
            font-weight: 500;
        }

        /* 結果表示用ボックス */
        .box {
            background-color: #FFFFFF;
            border-radius: 12px;
            padding: 24px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.04);
            margin-top: 20px;
            margin-bottom: 20px;
            border: 1px solid #E8EAED;
            line-height: 1.7;
            transition: transform 0.2s ease;
        }

        .box:hover {
            transform: translateY(-2px);
        }

        /* 各立場のアクセントカラー */
        .agree {
            border-top: 5px solid #3B82F6;
        }

        .disagree {
            border-top: 5px solid #EF4444;
        }

        .extra {
            border-top: 5px solid #8B5CF6;
            background-color: #F8FAFC;
        }

        .box strong {
            font-size: 1.1em;
            display: inline-block;
            margin-bottom: 8px;
        }

        /* 本文中の引用番号 */
        .citation-link {
            color: #7C3AED !important;
            font-size: 0.9em;
            font-weight: 600;
            text-decoration: underline;
            margin-left: 3px;
        }

        /* 参考情報源 */
        .source-link {
            color: #2563EB !important;
            text-decoration: none;
            font-size: 0.95em;
            overflow-wrap: anywhere;
        }

        .source-link:hover {
            text-decoration: underline;
        }

        /* テキストエリア */
        div[data-baseweb="textarea"] > div {
            background-color: #FFFFFF;
            border-radius: 12px;
            border: 1px solid #E8EAED;
            transition: all 0.3s ease;
        }

        div[data-baseweb="textarea"] > div:focus-within {
            border-color: #3B82F6;
            box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
        }

        /* ボタン */
        .stButton > button {
            width: 100%;
            border-radius: 12px;
            background: linear-gradient(135deg, #3B82F6, #2563EB);
            color: white;
            font-weight: 600;
            font-size: 1.1em;
            border: none;
            padding: 12px 24px;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(37, 99, 235, 0.3);
            color: white;
            border-color: transparent;
        }
    </style>
""", unsafe_allow_html=True)


# =========================
# ヘッダー
# =========================

st.markdown(
    '<div class="main-title">PolyView AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtext">'
    'あなたの意見に対して、賛否を中立的に提示する対話AI'
    '</div>',
    unsafe_allow_html=True
)


# =========================
# トピック例
# =========================

st.markdown(
    "<div style='color:#5F6368; "
    "font-size:0.95em; "
    "font-weight:600; "
    "margin-bottom:12px;'>"
    "💡 クリックしてコピーできる話題"
    "</div>",
    unsafe_allow_html=True
)

topics = [
    "ベーシックインカムは導入すべきだと思う？",
    "死刑制度は倫理に反してる？",
    "大学の無償化には賛成？反対？",
    "原発は必要だと思う？",
    "同性婚はあり？",
    "AIに規制は必要？",
    "選挙権年齢は18歳のままでいい？",
    "公共交通は無料にすべき？",
    "移民の受け入れ",
    "SNSでの発言に匿名性は必要か？",
    "マイナンバーカードの義務化に賛成？",
    "日本は防衛力を強化すべきか？",
    "コンビニの24時間営業は必要？",
    "給食の無償化は全国で実施した方がいい？",
    "週休3日制は導入すべき？",
    "選挙はオンライン投票を導入すべき？",
    "ジェンダー教育は義務教育に含めた方がいいのか",
    "カジノは合法化でOK？",
    "動物実験は倫理的に許される？",
    "最近のトランプ政権について",
    "消費税撤廃",
    "政治家の裏金問題",
    "マスコミによる情報統制は撤廃すべき？"
]

# ランダムに6個表示
random_topics = random.sample(topics, 6)

cards_html = (
    "<div style='display:flex; "
    "flex-wrap:wrap; gap:10px; "
    "margin-bottom:10px;'>"
)

for t in random_topics:

    safe_t = t.replace("'", "\\'")

    cards_html += f"""
    <div onclick="navigator.clipboard.writeText('{safe_t}')" style='
        background-color: #FFFFFF;
        border: 1px solid #E8EAED;
        border-radius: 20px;
        padding: 8px 16px;
        font-size: 0.9em;
        color: #3C4043;
        cursor: pointer;
        transition: all 0.2s ease;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
        display: inline-block;
    ' onmouseover="
        this.style.borderColor='#3B82F6';
        this.style.color='#3B82F6';
        this.style.transform='translateY(-1px)';
    " onmouseout="
        this.style.borderColor='#E8EAED';
        this.style.color='#3C4043';
        this.style.transform='translateY(0)';
    ">
        # {t}
    </div>
    """

cards_html += "</div>"

components.html(cards_html, height=110)


# =========================
# Utility
# =========================

def _get(obj, key, default=None):

    if obj is None:
        return default

    if isinstance(obj, dict):
        return obj.get(key, default)

    return getattr(obj, key, default)


# =========================
# URLの確認
# =========================

def valid_url(url):

    return (
        isinstance(url, str)
        and url.startswith(("https://", "http://"))
    )


# =========================
# URLの重複を削除
# =========================

def unique_sources(items):

    seen = set()
    result = []

    for item in items:

        url = item.get("url", "")

        if valid_url(url) and url not in seen:

            result.append(item)
            seen.add(url)

    return result


# =========================
# 引用URL・検索元URLの抽出
# =========================

def extract_url_citations(resp):

    citations = []
    search_sources = []

    output = _get(resp, "output", []) or []

    for item in output:

        item_type = _get(item, "type")

        # 本文中で引用された情報源
        if item_type == "message":

            contents = _get(item, "content", []) or []

            for part in contents:

                if _get(part, "type") != "output_text":
                    continue

                annotations = (
                    _get(part, "annotations", []) or []
                )

                for ann in annotations:

                    if _get(ann, "type") != "url_citation":
                        continue

                    url = _get(ann, "url", "") or ""
                    title = _get(ann, "title", "") or url

                    if valid_url(url):

                        citations.append({
                            "title": title,
                            "url": url
                        })

        # Web検索で参照された情報源
        elif item_type == "web_search_call":

            action = _get(item, "action")

            sources = (
                _get(action, "sources", []) or []
            )

            for source in sources:

                url = _get(source, "url", "") or ""
                title = _get(source, "title", "") or url

                if valid_url(url):

                    search_sources.append({
                        "title": title,
                        "url": url
                    })

    return (
        unique_sources(citations),
        unique_sources(search_sources)
    )


# =========================
# 本文中のURLを削除
# =========================

def strip_inline_urls(text):

    # 以下のようなURL表記を削除する
    # ([example.com](https://example.com))
    # [example.com](https://example.com)
    # https://example.com

    pattern = re.compile(
        r"\(\s*\[[^\]\n]+\]\(https?://[^\s()<>]+\)\s*\)"
        r"|\[[^\]\n]+\]\(https?://[^\s()<>]+\)"
        r"|<?https?://[^\s<>\[\]()、。！？「」『』]+>?"
    )

    removed_spans = list(pattern.finditer(text))

    cleaned_text = pattern.sub("", text)

    # URL削除後の引用位置を再計算
    def remap_index(index):

        index = max(0, min(index, len(text)))

        removed_length = sum(
            max(
                0,
                min(index, match.end()) - match.start()
            )
            for match in removed_spans
            if match.start() < index
        )

        return index - removed_length

    return cleaned_text, remap_index


# =========================
# 本文中に引用番号のみを表示
# =========================

def render_cited_text(resp, citations):

    url_numbers = {
        source["url"]: i
        for i, source in enumerate(citations, 1)
    }

    rendered_parts = []

    for item in _get(resp, "output", []) or []:

        if _get(item, "type") != "message":
            continue

        for part in _get(item, "content", []) or []:

            if _get(part, "type") != "output_text":
                continue

            original_text = _get(part, "text", "") or ""

            annotations = (
                _get(part, "annotations", []) or []
            )

            # 本文中の長いURLを削除
            text, remap_index = strip_inline_urls(
                original_text
            )

            insertions = {}

            for ann in annotations:

                if _get(ann, "type") != "url_citation":
                    continue

                url = _get(ann, "url", "") or ""

                if url not in url_numbers:
                    continue

                end_index = _get(ann, "end_index")

                if not isinstance(end_index, int):
                    continue

                # URL削除後の引用位置に変換
                end_index = remap_index(end_index)

                end_index = max(
                    0,
                    min(end_index, len(text))
                )

                # 引用番号の直前の余分な空白を調整
                while (
                    end_index > 0
                    and text[end_index - 1] in " \t"
                ):
                    end_index -= 1

                number = url_numbers[url]

                safe_url = html.escape(
                    url,
                    quote=True
                )

                # 本文には引用番号のみを表示
                link = (
                    f'<a class="citation-link" '
                    f'href="{safe_url}" '
                    f'target="_blank" '
                    f'rel="noopener noreferrer">'
                    f'[{number}]</a>'
                )

                if end_index not in insertions:
                    insertions[end_index] = []

                # 同じ位置の引用番号の重複を防止
                if link not in insertions[end_index]:

                    insertions[end_index].append(link)

            # 本文と引用番号を組み立てる
            cursor = 0
            result = []

            for position in sorted(insertions):

                result.append(
                    html.escape(
                        text[cursor:position]
                    )
                )

                result.extend(
                    insertions[position]
                )

                cursor = position

            result.append(
                html.escape(text[cursor:])
            )

            rendered = "".join(result)

            # 句読点前の余分な空白を削除
            rendered = re.sub(
                r"[ \t]+(?=[、。！？])",
                "",
                rendered
            )

            rendered = rendered.replace(
                "\n",
                "<br>"
            )

            rendered_parts.append(rendered)

    return "<br>".join(rendered_parts)


# =========================
# 賛成・反対意見の抽出
# =========================

def parse_agree_disagree(text):

    agree_match = re.search(
        r"🔵\s*賛成の立場：\s*(.*?)(?=🔴|$)",
        text,
        re.DOTALL
    )

    disagree_match = re.search(
        r"🔴\s*視点をずらした立場：\s*(.*?)(?=$)",
        text,
        re.DOTALL
    )

    agree = (
        agree_match.group(1).strip()
        if agree_match else ""
    )

    disagree = (
        disagree_match.group(1).strip()
        if disagree_match else ""
    )

    return agree, disagree


# =========================
# 参考情報源の表示
# =========================

def display_sources(sources):

    for i, source in enumerate(sources, 1):

        url = source["url"]
        title = source.get("title") or url

        if not valid_url(url):
            continue

        safe_url = html.escape(
            url,
            quote=True
        )

        safe_title = html.escape(title)

        st.markdown(
            f'<div style="margin-bottom:8px;">'
            f'{i}. '
            f'<a class="source-link" '
            f'href="{safe_url}" '
            f'target="_blank" '
            f'rel="noopener noreferrer">'
            f'{safe_title}'
            f'</a>'
            f'</div>',
            unsafe_allow_html=True
        )


# =========================
# 入力欄
# =========================

user_input = st.text_area(
    "💬 あなたの意見をご自由に入力してください",
    height=140,
    placeholder="例：AIはもっと規制されるべきだと思う。"
)


# =========================
# 実行
# =========================

if st.button("✨ 意見を分析する") and user_input.strip() != "":

    with st.spinner("AIが多角的な視点から分析中です..."):

        # 変数の初期化
        agree_text = ""
        disagree_text = ""
        extra_text = ""
        extra_html = ""

        citations = []
        search_sources = []

        search_error = False

        # -------------------------
        # 1) 🔵🔴 通常生成
        # Web検索なし
        # -------------------------

        system_main = (
            "あなたはユーザーの意見に対して、賛成と反対（視点ずらし）の両方の視点を提示するAIです。"
            "反対意見は多様な立場の一例を示すこと。極端な否定や扇情的な表現は避け、論理的で建設的に。"
            "ここでは補足は書かないでください。"
        )

        user_main = f"""
以下はユーザーの意見です：
「{user_input}」

この意見に対して、以下の形式で“必ず”出力してください（補足は出力しない）：

🔵 賛成の立場：
簡潔に賛成意見を2〜7文で述べてください。

🔴 視点をずらした立場：
簡潔に反対意見を2〜7文で述べてください。反対意見は多様な立場の一例を示すこと。極端な否定や扇情的な表現は避け、論理的で建設的に提示してください。
"""

        try:

            main_resp = client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "system",
                        "content": system_main
                    },
                    {
                        "role": "user",
                        "content": user_main
                    },
                ],
            )

            main_text = (
                main_resp.choices[0].message.content
                or ""
            )

            agree_text, disagree_text = (
                parse_agree_disagree(main_text)
            )

        except openai.RateLimitError:

            st.error(
                "現在、AIサービスの利用制限に達しています。"
                "時間をおいて再度お試しください。"
            )

            st.stop()

        except openai.APIError:

            st.error(
                "AIとの通信に失敗しました。"
                "時間をおいて再度お試しください。"
            )

            st.stop()


        # -------------------------
        # 2) 💡 補足情報
        # Web検索あり
        # -------------------------

        prefixes = [
            "補足になりますが、",
            "ちなみに、",
            "念のため付け加えると、",
            "ここで一つだけ補足すると、",
            "話題を広げる意味で補足すると、",
        ]

        chosen_prefix = random.choice(prefixes)

        extra_prompt = f"""
以下はユーザーの意見です：
「{user_input}」

この意見に関連する最近の社会的文脈・報道・統計・政策などの情報を踏まえつつ、
中立的な「補足」を2〜5文で作成してください。

制約：
- 冒頭は必ず「{chosen_prefix}」で始める
- 語り口は穏やかで、読者に考える余地を残す
- 断定しすぎず、必要に応じて「〜とされる」「〜との指摘がある」などで調整する
- 極端に扇情的な言い回しは避ける
- できるだけ公的機関・主要メディア・学術/統計など信頼性の高い情報に基づく
- 必ずWeb検索を実行してから補足文を作成する
- 主要な事実・統計・政策については、実際に参照した情報源を本文中で引用する
- Web検索ツールによる引用情報を使用する
- 存在しない情報源やURLを生成しない
- 確認できない情報は断定しない
- 意見と事実を区別する
- 出力は補足文のみとする
- 見出し・箇条書き・参考文献一覧・前置きは不要
"""

        try:

            extra_resp = client.responses.create(
                model="gpt-4o",
                input=extra_prompt,
                tools=[
                    {
                        "type": "web_search"
                    }
                ],
                tool_choice="required",
                include=[
                    "web_search_call.action.sources"
                ],
            )

            extra_text = (
                getattr(extra_resp, "output_text", "")
                or ""
            ).strip()

            # 引用情報源と検索元情報源を抽出
            citations, search_sources = (
                extract_url_citations(extra_resp)
            )

            # 本文のURLを削除し、引用番号のみ表示
            extra_html = render_cited_text(
                extra_resp,
                citations
            )

            # 本文が抽出できない場合の予備処理
            if not extra_html and extra_text:

                clean_text, _ = strip_inline_urls(
                    extra_text
                )

                extra_html = html.escape(
                    clean_text
                ).replace("\n", "<br>")

        except openai.APIError as e:

            search_error = True

            # 管理者用ログ
            print(
                "Web search API error:",
                type(e).__name__,
                getattr(e, "code", None)
            )


        # =========================
        # 結果表示
        # =========================

        st.markdown(
            "### 🔍 AIによる2つの視点と補足"
        )


        # -------------------------
        # 🔵 賛成の立場
        # -------------------------

        if agree_text:

            safe_agree = html.escape(
                agree_text
            ).replace("\n", "<br>")

            st.markdown(
                f'<div class="box agree">'
                f'<strong style="color:#2563EB;">'
                f'🔵 賛成の立場'
                f'</strong><br>'
                f'{safe_agree}'
                f'</div>',
                unsafe_allow_html=True
            )

        else:

            st.warning(
                "⚠️ 賛成の立場の抽出に失敗しました。"
            )


        # -------------------------
        # 🔴 視点をずらした立場
        # -------------------------

        if disagree_text:

            safe_disagree = html.escape(
                disagree_text
            ).replace("\n", "<br>")

            st.markdown(
                f'<div class="box disagree">'
                f'<strong style="color:#DC2626;">'
                f'🔴 視点をずらした立場'
                f'</strong><br>'
                f'{safe_disagree}'
                f'</div>',
                unsafe_allow_html=True
            )

        else:

            st.warning(
                "⚠️ 視点をずらした立場の抽出に失敗しました。"
            )


        # -------------------------
        # 💡 関連する補足情報
        # -------------------------

        if extra_html:

            st.markdown(
                f'<div class="box extra">'
                f'<strong style="color:#7C3AED;">'
                f'💡 関連する補足情報'
                f'</strong><br>'
                f'{extra_html}'
                f'</div>',
                unsafe_allow_html=True
            )

        elif search_error:

            st.warning(
                "⚠️ Web検索による補足情報の取得に失敗しました。"
                "時間をおいて再度お試しください。"
            )

        else:

            st.warning(
                "⚠️ 補足情報の生成に失敗しました。"
            )


        # =========================
        # 📚 参考情報源
        # =========================

        if citations:

            st.markdown(
                "#### 📚 参考情報源"
            )

            display_sources(citations)

        elif search_sources:

            st.markdown(
                "#### 🔎 Web検索で参照した情報源"
            )

            st.caption(
                "補足文中の個別の引用箇所は"
                "確認できませんでした。"
                "以下はWeb検索で参照された情報源です。"
            )

            display_sources(
                search_sources[:5]
            )

        elif extra_text and not search_error:

            st.warning(
                "今回の補足では、引用URLを取得できませんでした。"
                "情報の正確性は確認されていません。"
            )
