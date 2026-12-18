#!/usr/bin/env python3
"""
Level 0 (練習) - Issue C のテストスクリプト
問題: トップページのいちばん上の背景画像（校舎のイラスト）が表示されない
期待: styles.css の .hero の背景画像が、実際にある画像ファイルを指していること
"""

import re
import sys
from pathlib import Path


def test_hero_background_image():
    """
    styles.css内の.heroの背景画像のパスが、実際にあるファイルを指しているかをチェック
    """
    project_root = Path(__file__).parent.parent.parent
    frontend_dir = project_root / "frontend"
    styles_css = frontend_dir / "styles.css"

    if not styles_css.exists():
        print(f"❌ エラー: {styles_css} が見つかりません")
        return False

    with open(styles_css, 'r', encoding='utf-8') as f:
        content = f.read()

    # .hero のスタイルを探す（.hero-overlay や .hero h1 は対象にしない）
    block_match = re.search(r'\.hero\s*\{([^}]*)\}', content)

    if not block_match:
        print("❌ エラー: .hero のスタイルが見つかりません")
        return False

    # 背景画像のパスを探す
    # パターン: url('パス') / url("パス") / url(パス)
    url_match = re.search(r'url\(\s*[\'"]?([^\'")]+)[\'"]?\s*\)', block_match.group(1))

    if not url_match:
        print("❌ エラー: .hero の背景画像（url(...)）が見つかりません")
        return False

    image_path = url_match.group(1).strip()
    print(f"検出された背景画像のパス: {image_path}")

    # パスは styles.css のあるフォルダ（frontend）から見た場所
    if (frontend_dir / image_path).is_file():
        print(f"✅ 合格: 背景画像のファイルが見つかりました")
        return True
    else:
        print("❌ 不合格: 背景画像のパスの場所に、ファイルがありません。Issue Cの「どうあるべきか」を確認してください。")
        return False


def main():
    print("=" * 60)
    print("Level 0 (練習) - Issue C: トップページの背景画像のパスチェック")
    print("=" * 60)

    result = test_hero_background_image()

    print("=" * 60)
    if result:
        print("🎉 テスト合格！")
        sys.exit(0)
    else:
        print("💔 テスト不合格")
        sys.exit(1)


if __name__ == "__main__":
    main()
