from datetime import datetime


def add_alert(history, alert):

    alert["Date & Time"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    history.insert(0, alert)


def get_history(history):
    return history
