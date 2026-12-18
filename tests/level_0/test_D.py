#!/usr/bin/env python3
"""
Level 0 (練習) - Issue D のテストスクリプト
問題: トップページの「施設を探す」がボタンの見た目にならず、ただのリンクとして表示されている
期待: 「施設を探す」のリンクに class="btn" が指定されていること
"""

import re
import sys
from pathlib import Path


def test_hero_button_class():
    """
    index.html内の「施設を探す」リンクのclassが正しいかをチェック
    """
    project_root = Path(__file__).parent.parent.parent
    index_html = project_root / "frontend" / "index.html"

    if not index_html.exists():
        print(f"❌ エラー: {index_html} が見つかりません")
        return False

    with open(index_html, 'r', encoding='utf-8') as f:
        content = f.read()

    # 「施設を探す」リンクのclassを探す
    pattern = r'<a\s[^>]*class="([^"]*)"[^>]*>施設を探す</a>'
    match = re.search(pattern, content)

    if not match:
        print("❌ エラー: class が指定された「施設を探す」リンクが見つかりません")
        return False

    class_names = match.group(1).split()
    print(f"検出されたclass: {' '.join(class_names)}")

    # styles.css でボタンの見た目を決めているクラスは btn
    if "btn" in class_names:
        print("✅ 合格: class に btn が指定されています")
        return True
    else:
        print("❌ 不合格: ボタンの見た目になるクラスが指定されていません。Issue Dの「どうあるべきか」を確認してください。")
        return False


def main():
    print("=" * 60)
    print("Level 0 (練習) - Issue D: 「施設を探す」ボタンのクラス名チェック")
    print("=" * 60)

    result = test_hero_button_class()

    print("=" * 60)
    if result:
        print("🎉 テスト合格！")
        sys.exit(0)
    else:
        print("💔 テスト不合格")
        sys.exit(1)


if __name__ == "__main__":
    main()
