# Custom Dialog System (PySide6)

PySide6を使用した、完全無音・極上モダンライトモードの独自ダイアログシステムです。
標準の`QMessageBox`で発生するWindowsのシステムビープ音をカットし、アンチエイリアスの効いた美しい角丸透過ウィンドウを提供します。

## 特徴
- **システム音カット**: WindowsのOSビープ音が発生しません。
- **モダンデザイン**: 角丸、透過、ドロップシャドウを適用したクリーンなライトモードUI。
- **アニメーション**: 表示時にスムーズなフェードインとスライドアップアニメーションを実行。
- **簡単導入**: 1つのファイルで完結しており、他プロジェクトへの流用が容易です。
- **互換性**: `QMessageBox`のインターフェースに似せて設計されているため、既存のコードからの置き換えがスムーズです。

## 必要条件
- Python 3.x
- PySide6

```bash
pip install PySide6
```

## 導入方法

### 1. 共通ライブラリとして利用する場合
他のプロジェクトからこのダイアログを呼び出す場合は、以下のように `sys.path` にパスを追加することで、どこからでもインポート可能になります。

```python
import sys
from pathlib import Path

# 共通ライブラリ(カスタムダイアログ)のパスを追加
common_lib_path = str(Path(__file__).resolve().parent.parent / "Custom_dialog")
if common_lib_path not in sys.path:
    sys.path.append(common_lib_path)

from custom_dialog import QMessageBox
```

### 2. 同一ディレクトリに配置する場合
`custom_dialog.py`をプロジェクトのディレクトリに直接配置した場合は、通常のインポートが可能です。

```python
from custom_dialog import QMessageBox
```

## 使い方

### 1. 情報通知 (Information)
・**説明**: 通知用のダイアログを表示します。

・**引数**: `parent` 親ウィジェット, `title` タイトル, `message` メッセージ
```python
QMessageBox.information(None, "通知", "処理が正常に完了しました。")
```

### 2. 警告 (Warning)
・**説明**: 背景が薄赤色の警告ダイアログを表示します。

・**引数**: `parent` 親ウィジェット, `title` タイトル, `message` メッセージ
```python
QMessageBox.warning(None, "警告", "設定ファイルが見つかりません。")
```

### 3. エラー (Critical)
・**説明**: エラー通知用のダイアログを表示します（薄赤色テーマ）。

・**引数**: `parent` 親ウィジェット, `title` タイトル, `message` メッセージ
```python
QMessageBox.critical(None, "エラー", "予期せぬエラーが発生しました。")
```

### 4. 確認ダイアログ (Question)
・**説明**: 「はい」「いいえ」の選択肢を表示する確認ダイアログです。

・**引数**: `parent` 親ウィジェット, `title` タイトル, `message` メッセージ
```python
ans = QMessageBox.question(None, "確認", "データを保存しますか？")
if ans == QMessageBox.Yes:
    print("保存されました")
else:
    print("キャンセルされました")
```

### 5. 汎用選択ダイアログ (Select)
・**説明**: 任意のボタンを設定できるダイアログです。

・**引数**: `parent` 親ウィジェット, `title` タイトル, `message` メッセージ, `buttons` ボタンリスト, `cancel_button` キャンセルボタン(オプション)
```python
from custom_dialog import QMessageBox

# ボタン構成を (ID, ラベル) のリストで定義
buttons = [
    (10, "A"),
    (20, "B")
]

# ダイアログを表示
result = QMessageBox.select(
    None, 
    "選択", 
    "どちらを指定しますか？", 
    buttons=buttons, 
    cancel_button=(0, "キャンセル")
)

if result == 10:
    print("Aが選択されました")
elif result == 20:
    print("Bが選択されました")
else:
    print("キャンセルされました (または閉じられました)")
```

## パフォーマンス最適化（初回表示の遅延対策）

### 概要
影のエフェクト（QGraphicsDropShadowEffect）や複雑なスタイルシートを使用したカスタムUIは、描画エンジンの初期化コストにより、初回の呼び出し時のみ表示が数秒遅延する場合があります。

特に、起動時にウィンドウを表示しない「タスクバー常駐型アプリ」などの環境では、この初期化がユーザーの最初の操作タイミングと重なるため、レスポンスの低下として顕著に現れます。

### 対策：強制レンダリングによるウォームアップ
Qtの描画エンジンは、実際に画面に表示される直前までレンダリング計算を保留する性質があります。そのため、単にインスタンスを生成するだけでなく、画面外で描画プロセスを強制的に走らせることで、この遅延を解消できます。

本ライブラリでは `warmup()` メソッドを提供しており、内部で `grab()` を実行することで、スタイルシートのパースとエフェクトの計算を事前に完了させ、初回から高速なレスポンスを実現します。

### 使用方法
アプリケーションの初期化時（`QApplication` インスタンスの生成後）に、以下のメソッドを一度だけ呼び出してください。

```python
from custom_dialog import QMessageBox

# アプリ起動時のバックグラウンドで実行
QMessageBox.warmup()
```

この操作は画面外で行われるため、ウィンドウが一瞬表示されたり、タスクバーにアイコンが現れたりすることはありません。
