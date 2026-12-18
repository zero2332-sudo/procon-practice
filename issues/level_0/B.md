<!--
**姿勢 Attitude**
- より**具体的**に、明示する。Explain the issue **concretely**.
- **否定的**な言葉を使わなくても説明はできる。Explain the issue without **negative** sentence.
- 情報に**URL**があるならば書く。Write **URL** which indicates the information.
- 説明するよりも、**図示する**。**Image** is better than text.
 -->

## 画面・API (Page or API):
/credits.html

## 問題の簡単な説明 (Explain the problem):
画像クレジットのページのいちばん下にある「トップページに戻る」ボタンが見えません。ボタンに背景色が付いておらず、白い文字が白い背景に重なっています。

## どうあるべきか (To be):
 - 「トップページに戻る」ボタンは緑色（`#4a7c59`）の背景に白い文字で表示されるべきです。
 - ユーザーが一目でボタンを見つけられるようにする必要があります。

## 再現する手順 (Steps to reproduce the problem):
 1. ブラウザで `/credits.html` にアクセスする（`frontend/credits.html` をブラウザで直接開いても確認できます）
 2. 「📞 お問い合わせ」の説明文の下を確認する
 3. 空白があるだけで、ボタンが見えないことを確認

## その他の情報 (Other information):
**該当コード箇所:**
`frontend/credits.html` 60行目付近

```css
.back-link {
    display: inline-block;
    margin-top: 30px;
    padding: 10px 20px;
    backgroud: #4a7c59;  /* ← 現在の書き方 */
    color: white;
    text-decoration: none;
    border-radius: 5px;
    transition: background 0.3s;
}
```

**ヒント:**
- CSSのプロパティ名（コロンの左側の名前）のつづりを確認してみましょう
- つづりが違うプロパティは、ブラウザに無視されます
- これは練習用の問題です。点数には入りません

**現在の画面:**
<img src="./images/B_1.png" />

**正しいデザイン:**
<img src="./images/B_2.png" />

---

## プルリクエスト (Pull Request):

修正が完了したら、プルリクエストを作成してください。

**必須ラベル:**
- `level_0/B`

**PRタイトル例:**
```
[Level 0-B] 問題の簡単な説明
```
