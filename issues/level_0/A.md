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
トップページの見出しに誤字があります。「学校生活をもっと便理に」と表示されています。

## どうあるべきか (To be):
 - 「学校生活をもっと便利に」と表示されるべきです。
 - 正しい日本語表記である必要があります。

## 再現する手順 (Steps to reproduce the problem):
 1. ブラウザで `/index.html` にアクセスする（`frontend/index.html` をブラウザで直接開いても確認できます）
 2. 大きな画像のすぐ下にある、6枚のカードが並んだセクションまでスクロールする
 3. カードの上にある緑色の見出しを確認する
 4. 「学校生活をもっと便理に」と表示されていることを確認

## その他の情報 (Other information):
**該当コード箇所:**
`frontend/index.html` 39行目付近

```html
<section class="features">
    <div class="container">
        <h2>学校生活をもっと便理に</h2>
        <!-- ↑ 誤字を修正しましょう -->
        <div class="feature-grid">
```

**ヒント:**
- テキスト内容を確認して、正しい表記に修正しましょう
- これは練習用の問題です。点数には入りません

**現在の画面:**
<img src="./images/A_1.png" />

**正しいデザイン:**
<img src="./images/A_2.png" />

---

## プルリクエスト (Pull Request):

修正が完了したら、プルリクエストを作成してください。

**必須ラベル:**
- `level_0/A`

**PRタイトル例:**
```
[Level 0-A] 問題の簡単な説明
```
