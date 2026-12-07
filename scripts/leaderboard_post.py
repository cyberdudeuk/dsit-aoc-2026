"""Post the DSIT private leaderboard to #all-dsit-aoc once a day, so nobody has to copy it out by hand.

Runs from .github/workflows/leaderboard.yml in the guide's own repository only. It needs three settings:
- AOC_SESSION (secret): the Advent of Code session cookie of someone on the leaderboard. It lasts about a month.
- SLACK_WEBHOOK_URL (secret): an incoming webhook for #all-dsit-aoc.
- AOC_LEADERBOARD_ID (variable): the number before the dash in the join code.
Without them it prints the post instead of sending it, so it's safe to run anywhere.

Advent of Code asks for no more than one leaderboard request every 15 minutes. This makes one a day.
"""
import json
import os
import sys
import time
import urllib.request

YEAR = os.environ.get("AOC_YEAR", "2026")
USER_AGENT = "github.com/cyberdudeuk/dsit-aoc-2026 (daily leaderboard post for #all-dsit-aoc)"
TOP = 10
DAY = 24 * 60 * 60


def fetch(leaderboard_id, session):
    url = f"https://adventofcode.com/{YEAR}/leaderboard/private/view/{leaderboard_id}.json"
    request = urllib.request.Request(url, headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        if "json" not in response.headers.get("Content-Type", ""):
            raise SystemExit("Advent of Code didn't return the leaderboard. The session cookie has probably expired.")
        return json.load(response)


def plural(n, word):
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def name(member):
    return member.get("name") or f"anonymous user #{member['id']}"


def stars_since(member, since):
    """How many stars this member earned after the given time (seconds since 1970)."""
    return sum(1 for day in member.get("completion_day_level", {}).values()
               for part in day.values() if part.get("get_star_ts", 0) > since)


def pick_shoutouts(members, since):
    """Who gets a mention for the last 24 hours, beyond the top of the table.

    TODO: the rule that decides who is celebrated each morning. Return a list of short strings, one per person.
    """
    return []


def format_post(board, now):
    members = sorted(board["members"].values(), key=lambda m: (-m.get("local_score", 0), -m.get("stars", 0), name(m)))
    lines = [f":star: *DSIT Advent of Code: the leaderboard this morning* ({len(members)} taking part)"]
    for rank, member in enumerate(members[:TOP], start=1):
        lines.append(f"{rank}. {name(member)}: {plural(member.get('local_score', 0), 'point')}, {plural(member.get('stars', 0), 'star')}")
    if len(members) > TOP:
        lines.append(f"…and {len(members) - TOP} more. Every star counts, whenever you get to it.")
    shoutouts = pick_shoutouts(members, now - DAY)
    if shoutouts:
        lines += ["", ":tada: *Shout-outs*"] + [f"• {s}" for s in shoutouts]
    lines += ["", "Stuck? Ask in a thread, and keep spoilers in threads too. Coding in the open: "
              "https://cyberdudeuk.github.io/dsit-aoc-2026/"]
    return "\n".join(lines)


def send(webhook, text):
    data = json.dumps({"text": text}).encode()
    request = urllib.request.Request(webhook, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise SystemExit(f"Slack refused the post: HTTP {response.status}")


def main():
    session, board_id = os.environ.get("AOC_SESSION"), os.environ.get("AOC_LEADERBOARD_ID")
    if not session or not board_id:
        print("No AOC_SESSION or AOC_LEADERBOARD_ID set, so there's nothing to post. Skipping.")
        return
    text = format_post(fetch(board_id, session), time.time())
    webhook = os.environ.get("SLACK_WEBHOOK_URL")
    if webhook:
        send(webhook, text)
        print("Posted to Slack.")
    else:
        print("No SLACK_WEBHOOK_URL set. This is what would be posted:\n")
        print(text)


if __name__ == "__main__":
    sys.exit(main())
