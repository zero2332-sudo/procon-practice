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
トップページのいちばん上にある「施設を探す」が、ボタンの見た目になっていません。下線の付いた小さなリンクとして表示されています。

## どうあるべきか (To be):
 - 「施設を探す」はオレンジ色の背景に白い文字のボタンとして表示されるべきです。
 - ボタンの見た目は `frontend/styles.css` の `.btn` で決めています。リンクのクラス名は `btn` である必要があります。

## 再現する手順 (Steps to reproduce the problem):
 1. ブラウザで `/index.html` にアクセスする（`frontend/index.html` をブラウザで直接開いても確認できます）
 2. ページ上部の大きな画像の中にある「ようこそ、キャンパスライフNAVIへ」の下を確認する
 3. 「施設を探す」が小さなリンクとして表示されていることを確認

## その他の情報 (Other information):
**該当コード箇所:**
`frontend/index.html` 33行目付近

```html
<div class="hero-content">
    <h1>ようこそ、キャンパスライフNAVIへ</h1>
    <p>ドット情報専門学校の施設と年間行事を、在校生の口コミと一緒にご案内します</p>
    <a href="spots.html" class="bnt">施設を探す</a>
    <!-- ↑ クラス名を確認しましょう -->
</div>
```

`frontend/styles.css` 90行目付近

```css
.btn {
    display: inline-block;
    padding: 12px 30px;
    background: #ff6b35;
    color: white;
    /* ... */
}
```

**ヒント:**
- HTMLの `class` に書いた名前と、CSSの `.` のあとに書いた名前が同じときだけ、スタイルが当たります
- 直すのは `frontend/index.html` です。`frontend/styles.css` は直しません
- これは練習用の問題です。点数には入りません

**現在の画面:**
<img src="./images/D_1.png" />

**正しいデザイン:**
<img src="./images/D_2.png" />

---

## プルリクエスト (Pull Request):

修正が完了したら、プルリクエストを作成してください。

**必須ラベル:**
- `level_0/D`

**PRタイトル例:**
```
[Level 0-D] 問題の簡単な説明
```
