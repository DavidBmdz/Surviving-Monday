"""Email version. Someone emails the bot's address; the bot replies with a scene.
They answer with the NUMBER of their choice (1, 2...) and the story continues.
Setup: use a dedicated Gmail account with 2-step verification + an "App password".
Env vars: GAME_EMAIL, GAME_APP_PASSWORD   |   python email_bot.py"""
import email
import imaplib
import json
import os
import smtplib
import time
from email.message import EmailMessage
from story import get_scene

ADDRESS = os.environ["GAME_EMAIL"]
PASSWORD = os.environ["GAME_APP_PASSWORD"]
STATE_FILE = "players.json"


def load_state():
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)


def render(scene_id):
    s = get_scene(scene_id)
    lines = [f"{s['emoji']} {s['title']}", "", s["text"], ""]
    for i, (label, _) in enumerate(s["choices"], 1):
        lines.append(f"  {i}) {label}")
    lines += ["", "Reply with just the number of your choice."]
    return "\n".join(lines)


def first_text(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                return part.get_payload(decode=True).decode(errors="ignore")
        return ""
    return msg.get_payload(decode=True).decode(errors="ignore")


def first_number(body):
    # Only look at the first lines (ignore quoted old replies)
    for line in body.splitlines():
        line = line.strip()
        if line.startswith(">"):
            continue
        if line[:1].isdigit():
            return int(line[0])
    return None


def advance(current, choice):
    """New player (None) -> start scene. Otherwise follow their choice; invalid input repeats the scene."""
    if current is None:
        return "start"
    choices = get_scene(current)["choices"]
    if choice and 1 <= choice <= len(choices):
        return choices[choice - 1][1]
    return current


def send_reply(to, subject, body):
    m = EmailMessage()
    m["From"], m["To"] = ADDRESS, to
    m["Subject"] = subject if subject.lower().startswith("re:") else "Re: " + subject
    m.set_content(body)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(ADDRESS, PASSWORD)
        smtp.send_message(m)


def check_inbox():
    state = load_state()
    imap = imaplib.IMAP4_SSL("imap.gmail.com")
    imap.login(ADDRESS, PASSWORD)
    imap.select("INBOX")
    _, data = imap.search(None, "UNSEEN")
    for num in data[0].split():
        _, raw = imap.fetch(num, "(RFC822)")
        msg = email.message_from_bytes(raw[0][1])
        sender = email.utils.parseaddr(msg["From"])[1]
        scene_id = advance(state.get(sender), first_number(first_text(msg)))
        state[sender] = scene_id
        send_reply(sender, msg["Subject"] or "Survive Monday", render(scene_id))
    imap.logout()
    save_state(state)


if __name__ == "__main__":
    print("Email game running...")
    while True:
        try:
            check_inbox()
        except Exception as e:
            print("Error:", e)
        time.sleep(30)
