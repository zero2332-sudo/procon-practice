#!/usr/bin/env python3
"""
Level 0 (練習) - Issue E のテストスクリプト
問題: ページ上部のヘッダーの背景（緑色のグラデーション）が消え、メニューの文字が見えない
期待: styles.css の header の background と color が、それぞれ正しく区切られて指定されていること
"""

import re
import sys
from pathlib import Path


def test_header_declarations():
    """
    styles.css内のheaderのbackgroundとcolorが、セミコロンで正しく区切られているかをチェック
    """
    project_root = Path(__file__).parent.parent.parent
    styles_css = project_root / "frontend" / "styles.css"

    if not styles_css.exists():
        print(f"❌ エラー: {styles_css} が見つかりません")
        return False

    with open(styles_css, 'r', encoding='utf-8') as f:
        content = f.read()

    # header のスタイルを探す（.header-content は対象にしない）
    block_match = re.search(r'(?:^|\n)header\s*\{([^}]*)\}', content)

    if not block_match:
        print("❌ エラー: header のスタイルが見つかりません")
        return False

    # CSSのコメントを除いてから、セミコロンで区切ってプロパティを1つずつ取り出す
    block = re.sub(r'/\*.*?\*/', '', block_match.group(1), flags=re.DOTALL)
    declarations = {}
    for declaration in block.split(';'):
        if ':' not in declaration:
            continue
        name, value = declaration.split(':', 1)
        declarations[name.strip().lower()] = value.strip()

    print(f"検出されたプロパティ: {', '.join(declarations.keys())}")

    background = declarations.get('background', '')
    color = declarations.get('color', '')

    if not background:
        print("❌ 不合格: header の background が見つかりません。Issue Eの「どうあるべきか」を確認してください。")
        return False

    # 値の中にコロンがあれば、次のプロパティとつながってしまっている
    if ':' in background:
        print("❌ 不合格: background の指定が、次の行とつながっています。Issue Eの「どうあるべきか」を確認してください。")
        return False

    if not color:
        print("❌ 不合格: header の color が見つかりません。Issue Eの「どうあるべきか」を確認してください。")
        return False

    print("✅ 合格: background と color が正しく区切られて指定されています")
    return True


def main():
    print("=" * 60)
    print("Level 0 (練習) - Issue E: ヘッダーのスタイルの区切りチェック")
    print("=" * 60)

    result = test_header_declarations()

    print("=" * 60)
    if result:
        print("🎉 テスト合格！")
        sys.exit(0)
    else:
        print("💔 テスト不合格")
        sys.exit(1)


if __name__ == "__main__":
    main()
