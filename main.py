"""Raspberry Pi 4 project entry point.

卒業制作で Google Calendar API や LED マトリクス制御を追加しやすいように、
処理を小さな関数に分けた最小構成にしています。
"""


def load_calendar_events():
    """あとで Google Calendar API の予定取得処理を追加する場所です。"""
    return []


def update_display(events):
    """あとで LED マトリクスなどの表示処理を追加する場所です。"""
    if not events:
        print("表示する予定はまだありません。")
        return

    for event in events:
        print(f"予定: {event}")


def main():
    print("Raspberry Pi 4 Pythonプロジェクトを起動しました。")
    events = load_calendar_events()
    update_display(events)


if __name__ == "__main__":
    main()
