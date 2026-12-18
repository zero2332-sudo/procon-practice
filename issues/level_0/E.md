<!--
**姿勢 Attitude**
- より**具体的**に、明示する。Explain the issue **concretely**.
- **否定的**な言葉を使わなくても説明はできる。Explain the issue without **negative** sentence.
- 情報に**URL**があるならば書く。Write **URL** which indicates the information.
- 説明するよりも、**図示する**。**Image** is better than text.
 -->

## 画面・API (Page or API):
/index.html（ほかのページのヘッダーも同じです）

## 問題の簡単な説明 (Explain the problem):
ページのいちばん上のヘッダーに、緑色の背景が付いていません。背景が白くなり、右側のメニュー（ホーム、施設、教室など）の白い文字が見えません。

## どうあるべきか (To be):
 - ヘッダーは緑色のグラデーションの背景に、白い文字で表示されるべきです。
 - メニューの「ホーム」「施設」「教室」「食堂」「年間行事」「校内マップ」が読める必要があります。

## 再現する手順 (Steps to reproduce the problem):
 1. ブラウザで `/index.html` にアクセスする（`frontend/index.html` をブラウザで直接開いても確認できます）
 2. ページのいちばん上の「🏫 キャンパスライフNAVI」と書かれた部分を確認する
 3. 背景が白く、右側のメニューが見えないことを確認

## その他の情報 (Other information):
**該当コード箇所:**
`frontend/styles.css` 14行目付近

```css
header {
    background: linear-gradient(135deg, #2c5f2d 0%, #97bc62 100%)
    color: white;
    padding: 1rem 0;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
}
```

**ヒント:**
- CSSでは、`プロパティ: 値;` を1つのまとまりとして書きます
- ほかの行と見比べて、行の終わりの記号を確認してみましょう。色の値は合っています
- これは練習用の問題です。点数には入りません

**現在の画面:**
<img src="./images/E_1.png" />

**正しいデザイン:**
<img src="./images/E_2.png" />

---

## プルリクエスト (Pull Request):

修正が完了したら、プルリクエストを作成してください。

**必須ラベル:**
- `level_0/E`

**PRタイトル例:**
```
[Level 0-E] 問題の簡単な説明
```
