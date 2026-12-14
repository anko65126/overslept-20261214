import os

EXCUSE = (
    "I set 14 alarms, and my phone helpfully grouped them into a "
    "sleep routine called Do Not Disturb Until Regret."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    emit()
