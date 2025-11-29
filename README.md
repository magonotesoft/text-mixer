# 📝 テキストミックスツール

2つのテキストをミックス・分割できるWebアプリケーションです。

## 🌟 機能

### ミックス機能
- 2つのテキストを行ごとに交互に結合
- 空行の追加/非追加を選択可能

### 分割機能
- ミックスされたテキストを元の2つに分割
- 空行の有無に対応

## 🚀 ローカルで試す

### 1. リポジトリをクローン
```bash
git clone https://github.com/YOUR_USERNAME/text-mixer.git
cd text-mixer
```

### 2. 依存ライブラリをインストール
```bash
pip install -r requirements.txt
```

### 3. アプリを起動
```bash
python app.py
```

### 4. ブラウザでアクセス
```
http://localhost:5000
```

## 📁 ファイル構成

```
text-mixer/
├── app.py              # Flaskアプリのメイン
├── requirements.txt    # 依存ライブラリ
├── templates/
│   └── index.html     # フロントエンド
└── README.md          # このファイル
```

## 🌐 Renderへのデプロイ方法

### 1. GitHubにpush
```bash
git add .
git commit -m "Initial commit"
git push origin main
```

### 2. Renderでデプロイ
1. [Render](https://render.com)にアクセス
2. 「New +」→「Web Service」を選択
3. GitHubリポジトリを連携
4. 以下の設定を入力：
   - **Name**: text-mixer（任意）
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. 「Create Web Service」をクリック

数分でデプロイ完了！URLが発行されます。

## 💡 使い方

### ミックス
1. 「ミックス」タブを選択
2. テキスト1とテキスト2を入力
3. 「ミックス実行」をクリック

### 分割
1. 「分割」タブを選択
2. ミックスされたテキストを入力
3. 「分割実行」をクリック

## 📝 ライセンス

MIT License