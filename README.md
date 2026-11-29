# growth-ops
growth-opsは、マーケティングデータの分析、業務自動化、AIによる施策提案を目的とするプロジェクトです。
このPRではPython 3.12とuvを使用する開発基盤を整備し、これらの機能はまだ実装していません。

## セットアップ

[uv](https://docs.astral.sh/uv/getting-started/installation/)をインストールし、
リポジトリのルートで実行します。

```sh
uv python install 3.12
uv sync --locked
```

`uv.lock`に記録された依存関係と、開発用のpytest・Ruffを`.venv`へインストールします。
パッケージ本体は編集可能な状態でインストールされます。

## 開発時の確認

```sh
uv run --locked python --version
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format .
uv run --locked ruff format --check .
uv run --locked python -c 'import growth_ops; print(growth_ops.__name__)'
uv build
```

テストは、インストール済みの`growth_ops`をimportでき、配布パッケージのバージョンを
取得できることを確認します。ビルドしたwheelとソース配布物は`dist/`に出力されます。

## 構成

- `src/growth_ops/`: Pythonパッケージ
- `tests/`: pytestによるテスト
- `pyproject.toml`: パッケージ情報、依存関係、テスト・静的検査の設定
- `uv.lock`: 解決済みの依存関係
- `.python-version`: 使用するPythonのバージョン
