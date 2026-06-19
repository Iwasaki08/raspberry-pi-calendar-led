#!/bin/zsh

set -e

error_exit() {
  echo "エラー: $1" >&2
  exit 1
}

echo "MacBook側の送信処理を開始します。"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  error_exit "ここはGitリポジトリではありません。先に git init または git clone を行ってください。"
fi

if [ $# -gt 0 ]; then
  COMMIT_MESSAGE="$*"
else
  COMMIT_MESSAGE="自動更新: $(date '+%Y-%m-%d %H:%M:%S')"
fi

echo "変更ファイルを確認して追加します..."
git add . || error_exit "git add に失敗しました。"

if git diff --cached --quiet; then
  echo "コミットする変更はありません。commitはスキップします。"
else
  echo "コミットを作成します: ${COMMIT_MESSAGE}"
  git commit -m "${COMMIT_MESSAGE}" || error_exit "git commit に失敗しました。ユーザー名やメール設定を確認してください。"
fi

echo "GitHubへpushします..."
git push || error_exit "git push に失敗しました。ネットワーク、GitHub認証、リモート設定を確認してください。"

echo "送信が完了しました。Raspberry Pi側で ./update.sh を実行すると最新版を取得できます。"
