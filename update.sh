#!/bin/bash

set -e

error_exit() {
  echo "エラー: $1" >&2
  exit 1
}

RUN_AFTER_UPDATE="false"

if [ "$1" = "--run" ]; then
  RUN_AFTER_UPDATE="true"
elif [ $# -gt 0 ]; then
  error_exit "使い方: ./update.sh または ./update.sh --run"
fi

echo "Raspberry Pi側のファイル更新処理を開始します。"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  error_exit "ここはGitリポジトリではありません。先に git clone で取得したフォルダへ移動してください。"
fi

echo "GitHubから最新版を取得します..."
git pull || error_exit "git pull に失敗しました。ネットワーク接続やGitHubのリポジトリURLを確認してください。"

if [ ! -f "main.py" ]; then
  error_exit "main.py が見つかりません。ファイル名や現在のフォルダを確認してください。"
fi

if [ -f "requirements.txt" ]; then
  echo "requirements.txt が見つかりました。"
  echo "初回セットアップや依存関係を追加した後は、必要に応じて次を実行してください:"
  echo "python3 -m pip install -r requirements.txt"
fi

echo "ファイルの更新が完了しました。"

if [ "${RUN_AFTER_UPDATE}" = "true" ]; then
  echo "--run が指定されたため、Pythonプログラムを実行します..."
  python3 main.py || error_exit "python3 main.py の実行に失敗しました。エラーメッセージを確認してください。"
  echo "実行が完了しました。"
else
  echo "今回は実行しません。実行したい場合は次のどちらかを使ってください:"
  echo "python3 main.py"
  echo "./update.sh --run"
fi
