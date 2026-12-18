<!--
**姿勢 Attitude**
- より**具体的**に、明示する。Explain the issue **concretely**.
- **否定的**な言葉を使わなくても説明はできる。Explain the issue without **negative** sentence.
- 情報に**URL**があるならば書く。Write **URL** which indicates the information.
- 説明するよりも、**図示する**。**Image** is better than text.
 -->

## 画面・API (Page or API):
/index.html

## 問題の簡単な説明 (Explain the problem):
トップページのいちばん上の背景画像（校舎のイラスト）が表示されていません。背景が濃い緑色の1色になっています。

## どうあるべきか (To be):
 - 「ようこそ、キャンパスライフNAVIへ」の後ろに、校舎のイラストが表示されるべきです。
 - CSSに書いた画像のパスは、実際にある画像ファイルを指している必要があります。

## 再現する手順 (Steps to reproduce the problem):
 1. ブラウザで `/index.html` にアクセスする（`frontend/index.html` をブラウザで直接開いても確認できます）
 2. ページ上部の「ようこそ、キャンパスライフNAVIへ」の後ろの背景を確認する
 3. 校舎のイラストがなく、濃い緑色の1色になっていることを確認

## その他の情報 (Other information):
**該当コード箇所:**
`frontend/styles.css` 54行目付近

```css
.hero {
    background: url('assets/images/ui/hero-bg.png') center/cover;  /* ← 画像のパスを確認しましょう */
    height: 500px;
    /* ... */
}
```

**ヒント:**
- `url('...')` の中には、画像ファイルの場所を `frontend` フォルダから見たパスで書きます
- `frontend/assets/images/ui/` フォルダを開いて、中にある画像ファイルの名前と見比べてみましょう
- これは練習用の問題です。点数には入りません

**現在の画面:**
<img src="./images/C_1.png" />

**正しいデザイン:**
<img src="./images/C_2.png" />

---

## プルリクエスト (Pull Request):

修正が完了したら、プルリクエストを作成してください。

**必須ラベル:**
- `level_0/C`

**PRタイトル例:**
```
[Level 0-C] 問題の簡単な説明
```
