# IT Support Ticket System

FastAPI と PostgreSQL を使用して作成した、ITサポート業務を想定したチケット管理APIです。  
問い合わせ内容、優先度、カテゴリ、対応状況、担当者を管理し、運用保守・ヘルプデスク業務で使用される基本的なチケット管理の流れを学習することを目的としています。

## Overview

本プロジェクトは、ITサポート・運用保守業務を想定した学習用のREST APIプロジェクトです。

ユーザーからの問い合わせをチケットとして登録し、一覧取得、詳細確認、ステータス変更、担当者変更、優先度変更、削除などの基本機能を実装しました。  
また、PostgreSQLを使用したデータ保存、DockerによるDB環境構築、pytestによるAPIテスト、SQL練習用クエリの作成も行っています。

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker / Docker Compose
- pytest
- Pydantic

## Features

- チケット登録
- チケット一覧取得
- チケット詳細取得
- ステータス変更
- 担当者変更
- 優先度変更
- チケット削除
- ステータス・優先度・カテゴリのバリデーション
- 完了日時（closed_at）の記録
- 条件指定によるチケット検索
- SQL練習用クエリ作成
- pytestによる基本APIテスト

## Ticket Fields

| Field | Description |
|---|---|
| title | 問い合わせタイトル |
| description | 問い合わせ内容 |
| category | 問い合わせカテゴリ |
| priority | 優先度 |
| status | 対応状況 |
| requester_name | 依頼者名 |
| assigned_to | 担当者 |
| created_at | 作成日時 |
| updated_at | 更新日時 |
| closed_at | 完了日時 |

## Category

以下のカテゴリを使用しています。

- Account
- Network
- Hardware
- Software
- Security
- Other

## Priority

以下の優先度を使用しています。

- low
- medium
- high

## Status

以下のステータスを使用しています。

- open
- in_progress
- closed

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | APIルート確認 |
| GET | /health | ヘルスチェック |
| POST | /tickets | チケット登録 |
| GET | /tickets | チケット一覧取得・条件検索 |
| GET | /tickets/{ticket_id} | チケット詳細取得 |
| PATCH | /tickets/{ticket_id}/status | ステータス変更 |
| PATCH | /tickets/{ticket_id}/assignee | 担当者変更 |
| PATCH | /tickets/{ticket_id}/priority | 優先度変更 |
| DELETE | /tickets/{ticket_id} | チケット削除 |

## Project Structure

```text
it-support-ticket-system
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
├── sql
│   └── practice_queries.sql
├── tests
│   ├── conftest.py
│   └── test_main.py
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup

### 1. Clone repository

```bash
git clone <repository-url>
cd it-support-ticket-system
```

### 2. Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install packages

```bash
pip install -r requirements.txt
```

### 4. Create `.env`

```env
DATABASE_URL=postgresql://support_user:support_password@localhost:5433/ticket_db
```

※ ローカルの5432ポートを他のPostgreSQLコンテナで使用している場合を想定し、本プロジェクトでは5433ポートを使用しています。

### 5. Start PostgreSQL

```bash
docker compose up -d
```

### 6. Run FastAPI server

```bash
uvicorn app.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Example Request

### Create Ticket

```json
{
  "title": "Login issue",
  "description": "User cannot log in to the internal system.",
  "category": "Account",
  "priority": "high",
  "requester_name": "Test User",
  "assigned_to": "Helpdesk"
}
```

## SQL Practice

`sql/practice_queries.sql` に、運用保守・ITサポート業務を想定したSQL練習用クエリを作成しました。

主な内容:

- 未完了チケットの取得
- 優先度別チケット取得
- カテゴリ別チケット件数集計
- ステータス別チケット件数集計
- 担当者別チケット件数集計
- 平均対応時間の算出
- 完了済みチケットごとの対応時間確認

## Run Tests

pytestを使用して、基本的なAPI動作確認テストを作成しています。

```bash
pytest
```

Test examples:

- ヘルスチェック確認
- チケット登録確認
- チケット詳細取得確認
- ステータス更新確認
- 不正なステータス入力時のバリデーション確認
- チケット削除確認

## Learning Points

このプロジェクトを通じて、以下の内容を学習しました。

- FastAPIによるREST APIの基本実装
- PostgreSQLとSQLAlchemyを使用したデータベース連携
- Docker ComposeによるPostgreSQL環境構築
- Pydantic Enumを使用した入力値バリデーション
- チケット管理業務を想定したAPI設計
- SQLによるデータ確認・集計
- pytestによるAPIテスト

## Future Improvements

今後の改善点として、以下を検討しています。

- AlembicによるDBマイグレーション管理
- 認証機能の追加
- テスト専用DBの分離
- GitHub Actionsによる自動テスト
- ルーター分割によるコード構成の整理
- 簡易フロントエンド画面の追加

## Purpose

未経験からITサポート・運用保守・業務システム開発補助職を目指すため、問い合わせ管理、SQLによるデータ確認、APIの基本操作を学習する目的で作成しました。