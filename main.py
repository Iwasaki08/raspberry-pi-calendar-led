"""Google Calendarから直近3日間の予定を取得するサンプル。

MacBookで開発し、Raspberry Pi 4で実行する想定です。
OAuth認証ファイルの credentials.json と token.json はGitHubへ上げません。
"""

from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo


SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
TIME_ZONE = ZoneInfo("Asia/Tokyo")
CALENDAR_ID = "primary"
DAYS_TO_FETCH = 3
CREDENTIALS_FILE = Path("credentials.json")
TOKEN_FILE = Path("token.json")


def get_calendar_service():
    """Google Calendar APIへ接続するためのserviceを作成します。"""
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "Google Calendar用ライブラリが見つかりません。"
            "先に python3 -m pip install -r requirements.txt を実行してください。"
        ) from exc

    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_FILE.exists():
                raise FileNotFoundError(
                    "credentials.json が見つかりません。"
                    "Google Cloud ConsoleでOAuthクライアントを作成し、"
                    "このフォルダに credentials.json として保存してください。"
                )

            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE),
                SCOPES,
            )
            creds = flow.run_local_server(port=0)

        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")

    return build("calendar", "v3", credentials=creds)


def get_fetch_period():
    """今日0時から3日後0時までを取得範囲にします。"""
    start = datetime.combine(date.today(), time.min, tzinfo=TIME_ZONE)
    end = start + timedelta(days=DAYS_TO_FETCH)
    return start, end


def format_event_time(event):
    """終日予定と時刻付き予定の表示を分けます。"""
    start_info = event.get("start", {})

    if "dateTime" in start_info:
        start_at = datetime.fromisoformat(start_info["dateTime"])
        return start_at.astimezone(TIME_ZONE).strftime("%m/%d %H:%M")

    if "date" in start_info:
        start_day = date.fromisoformat(start_info["date"])
        return start_day.strftime("%m/%d 終日")

    return "日時未設定"


def load_calendar_events():
    """Google Calendarから直近3日間の予定を取得します。"""
    service = get_calendar_service()
    start, end = get_fetch_period()

    result = (
        service.events()
        .list(
            calendarId=CALENDAR_ID,
            timeMin=start.isoformat(),
            timeMax=end.isoformat(),
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )

    events = []
    for item in result.get("items", []):
        events.append(
            {
                "time": format_event_time(item),
                "summary": item.get("summary", "タイトルなし"),
            }
        )

    return events


def update_display(events):
    """あとでLEDマトリクスなどの表示処理に置き換えやすい場所です。"""
    if not events:
        print("直近3日間の予定はありません。")
        return

    print("直近3日間の予定:")
    for event in events:
        print(f"- {event['time']} {event['summary']}")


def main():
    print("Google Calendarの直近3日間の予定を取得します。")

    try:
        events = load_calendar_events()
    except Exception as exc:
        print(f"予定の取得に失敗しました: {exc}")
        return

    update_display(events)


if __name__ == "__main__":
    main()
