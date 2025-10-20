# backend/Dockerfile

# 1. ベースイメージ（軽量 & セキュア）
FROM python:3.11-slim

# 2. 作業ディレクトリ
WORKDIR /app

# 3. 依存ライブラリをコピー・インストール（キャッシュ効くように先に処理）
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. アプリ本体をコピー
COPY . .

# 5. FastAPI を uvicorn で起動
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
