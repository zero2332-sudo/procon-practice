#!/usr/bin/env python3
"""
Level 0 (練習) - Issue B のテストスクリプト
問題: credits.htmlの「トップページに戻る」ボタンに背景色が付かず、文字が見えない
期待: .back-link に背景色（background または background-color）が指定されていること
"""

import re
import sys
from pathlib import Path


def test_back_link_background():
    """
    credits.html内の.back-linkに背景色が正しく指定されているかをチェック
    """
    project_root = Path(__file__).parent.parent.parent
    credits_html = project_root / "frontend" / "credits.html"

    if not credits_html.exists():
        print(f"❌ エラー: {credits_html} が見つかりません")
        return False

    with open(credits_html, 'r', encoding='utf-8') as f:
        content = f.read()

    # .back-link のスタイルを探す（.back-link:hover は対象にしない）
    # パターン: .back-link { ... }
    block_match = re.search(r'\.back-link\s*\{([^}]*)\}', content)

    if not block_match:
        print("❌ エラー: .back-link のスタイルが見つかりません")
        return False

    # CSSのコメントを除いてから、プロパティを1つずつ取り出す
    block = re.sub(r'/\*.*?\*/', '', block_match.group(1), flags=re.DOTALL)
    declarations = {}
    for declaration in block.split(';'):
        if ':' not in declaration:
            continue
        name, value = declaration.split(':', 1)
        declarations[name.strip().lower()] = value.strip()

    print(f"検出されたプロパティ: {', '.join(declarations.keys())}")

    # 背景色の指定（background または background-color）を探す
    for name in ('background', 'background-color'):
        value = declarations.get(name, '')
        if value and value.lower() not in ('none', 'transparent'):
            print(f"✅ 合格: {name} が {value} で指定されています")
            return True

    print("❌ 不合格: ボタンの背景色が正しく指定されていません。Issue Bの「どうあるべきか」を確認してください。")
    return False


def main():
    print("=" * 60)
    print("Level 0 (練習) - Issue B: 「トップページに戻る」ボタンの背景色チェック")
    print("=" * 60)

    result = test_back_link_background()

    print("=" * 60)
    if result:
        print("🎉 テスト合格！")
        sys.exit(0)
    else:
        print("💔 テスト不合格")
        sys.exit(1)


if __name__ == "__main__":
    main()
