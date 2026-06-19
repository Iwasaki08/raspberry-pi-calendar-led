# Raspberry Pi 4 Python デプロイ補助ツール

## 1. このツールの目的

MacBookで作成したPythonプロジェクトをGitHubへpushし、Raspberry Pi 4側でgit pullして最新版を反映するための小型ツールです。

大学Wi-FiなどでMacBookからRaspberry PiへSSH接続できない場合でも、GitHubを経由して安全に更新できます。Raspberry Pi側でCodexを使う必要はありません。

## 2. MacBook側の初回準備

MacBookにGitが入っていることを確認します。

```bash
git --version
```

まだGitHubリポジトリを作っていない場合は、GitHub上で新しいリポジトリを作成してください。

このプロジェクトフォルダで、最初にGitの設定を行います。

```bash
git init
git remote add origin <GitHubのリポジトリURL>
chmod +x send.sh
```

初回だけ、Gitのユーザー名とメールアドレスが必要になることがあります。

```bash
git config --global user.name "あなたの名前"
git config --global user.email "あなたのメールアドレス"
```

## 3. Raspberry Pi側の初回準備

Raspberry Pi OSで必要なソフトをインストールします。

```bash
sudo apt update
sudo apt install -y git python3 python3-pip
```

GitHubからプロジェクトを取得します。

```bash
git clone <GitHubのリポジトリURL>
cd <リポジトリ名>
chmod +x update.sh
```

`requirements.txt` にライブラリを追加した場合は、初回または依存関係を変更したタイミングで次を実行してください。

```bash
python3 -m pip install -r requirements.txt
```

Google Calendar APIを使う場合は、Google Cloud ConsoleでOAuthクライアントを作成し、ダウンロードした認証ファイルを次の名前でこのフォルダに置きます。

```text
credentials.json
```

`credentials.json` は秘密情報なので、GitHubには上げないでください。

## 4. MacBookからGitHubへ送る方法

変更をGitHubへ送るには、MacBook側で次を実行します。

```bash
./send.sh
```

コミットメッセージを指定する場合は、次のように書きます。

```bash
./send.sh "予定取得処理を修正"
```

引数を省略した場合は、日時付きのメッセージで自動コミットします。変更がない場合はcommitをスキップし、pushだけ実行します。

## 5. Raspberry Piで最新版を取得する方法

Raspberry Pi側で、プロジェクトフォルダに移動して実行します。

```bash
cd <リポジトリ名>
./update.sh
```

このスクリプトは、GitHubから最新版のファイルを取得してRaspberry Pi内のフォルダに保存します。通常は `main.py` を自動実行しません。

Pythonプログラムを実行したい場合は、必要なタイミングで次を実行します。

```bash
python3 main.py
```

現在の `main.py` は、Google Calendarから今日を含む直近3日間の予定を取得して表示します。初回実行時はGoogleアカウントの認証が必要です。認証が成功すると `token.json` が作成され、次回以降はその認証情報を使います。

`token.json` も秘密情報なので、GitHubには上げないでください。

更新後に続けて実行したい場合だけ、次のように `--run` を付けます。

```bash
./update.sh --run
```

## 6. よくあるエラーと対処法

`ここはGitリポジトリではありません` と表示された場合:

```bash
pwd
ls
```

今いるフォルダが正しいか確認してください。Raspberry Pi側では `git clone` したフォルダに移動してから `./update.sh` を実行します。

`git push に失敗しました` と表示された場合:

```bash
git remote -v
```

GitHubのURLが正しいか、GitHubにログインできているかを確認してください。

`git pull に失敗しました` と表示された場合:

```bash
ping github.com
git status
```

Raspberry Piがインターネットにつながっているか、ローカル変更とGitHub上の変更が衝突していないかを確認してください。

`python3 main.py の実行に失敗しました` と表示された場合:

```bash
python3 main.py
```

直接実行して、表示されたPythonのエラーメッセージを確認してください。

## 7. GitHubに上げてはいけないファイルの注意

Google Calendar APIを使う場合、OAuth関連の認証情報は絶対にGitHubへ上げないでください。

特に次のファイルは秘密情報を含む可能性があります。

```text
.env
token.json
client_secret.json
credentials.json
```

このプロジェクトでは `.gitignore` により、これらのファイルをGitHubへ上げない設定にしています。

念のため、push前に次のコマンドで含まれるファイルを確認できます。

```bash
git status
```

## 8. 実行権限の付け方

スクリプトを実行するには、最初に実行権限を付けます。

MacBook側:

```bash
chmod +x send.sh
```

Raspberry Pi側:

```bash
chmod +x update.sh
```

実行権限を付けたら、次のように実行できます。

```bash
./send.sh "LED表示処理を修正"
./update.sh
```

Raspberry Pi側でプログラムも実行したい場合は、次のように実行します。

```bash
python3 main.py
```
