#!/usr/bin/env python3
"""
Level 0 (練習) - Issue A のテストスクリプト
問題: トップページの見出しに「学校生活をもっと便理に」という誤字
期待: 「学校生活をもっと便利に」と表示されること
"""

import sys
from pathlib import Path


def test_features_heading_text():
    """
    index.html内の見出し「学校生活をもっと便利に」が正しいかをチェック
    """
    project_root = Path(__file__).parent.parent.parent
    index_html = project_root / "frontend" / "index.html"

    if not index_html.exists():
        print(f"❌ エラー: {index_html} が見つかりません")
        return False

    with open(index_html, 'r', encoding='utf-8') as f:
        content = f.read()

    # 正しいテキスト
    correct_text = "学校生活をもっと便利に"
    # 間違ったテキスト
    wrong_text = "学校生活をもっと便理に"

    if correct_text in content:
        print(f"✅ 合格: 「{correct_text}」が正しく表示されています")
        return True
    elif wrong_text in content:
        print(f"❌ 不合格: テキストに誤字があります。Issue Aの「どうあるべきか」を確認してください。")
        return False
    else:
        print(f"❌ エラー: 見出しのテキストが見つかりません")
        return False


def main():
    print("=" * 60)
    print("Level 0 (練習) - Issue A: トップページの見出しの誤字チェック")
    print("=" * 60)

    result = test_features_heading_text()

    print("=" * 60)
    if result:
        print("🎉 テスト合格！")
        sys.exit(0)
    else:
        print("💔 テスト不合格")
        sys.exit(1)


if __name__ == "__main__":
    main()
