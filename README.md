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

### 5. ファイル/フォルダ選択ダイアログ (独自機能)
「ファイルを指定」か「フォルダを指定」かを選択させる特別なダイアログです。
```python
from custom_dialog import CustomMessageBox, FileOrFolderDialog

result = CustomMessageBox.file_or_folder(None, "選択", "どちらを指定しますか？")

if result == FileOrFolderDialog.FILE:
    print("ファイルが選択されました")
elif result == FileOrFolderDialog.FOLDER:
    print("フォルダが選択されました")
```

## ライセンス
自由にご利用・改変いただけます。
