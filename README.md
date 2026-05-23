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

# 共通ライブラリ(カスタムダイアログ)のパスを追加
common_lib_path = r"[LOCAL_PATH]\02_DATA\41_Script_Projects\02_python\Custom_dialog"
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
```python
QMessageBox.information(None, "通知", "処理が正常に完了しました。")
```

### 2. 警告 (Warning)
背景が薄赤色になり、警告を強調します。
```python
QMessageBox.warning(None, "警告", "設定ファイルが見つかりません。")
```

### 3. エラー (Critical)
重大なエラーを通知する際に使用します（薄赤色テーマ）。
```python
QMessageBox.critical(None, "エラー", "予期せぬエラーが発生しました。")
```

### 4. 確認ダイアログ (Question)
「はい」「いいえ」の選択肢を表示します。
```python
ans = QMessageBox.question(None, "確認", "データを保存しますか？")
if ans == QMessageBox.Yes:
    print("保存されました")
else:
    print("キャンセルされました")
```

### 5. 汎用選択ダイアログ (Select)
任意のボタン名と、クリック時に返されるIDを自由に設定できるダイアログです。
「独自の複数選択肢」が必要な場合に使用します。

```python
from custom_dialog import QMessageBox

# ボタン構成を (ID, ラベル) のリストで定義
buttons = [
    (10, "A"),
    (20, "B")
]

# ダイアログを表示（キャンセルボタンも設定可能）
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
