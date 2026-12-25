#!/usr/bin/env python3
"""Track daily check-in tasks with streaks. No dependencies."""
import argparse, json, os, sys
from datetime import date, timedelta

DATA = os.path.expanduser("~/.daily-checkin.json")

def load():
    if os.path.exists(DATA):
        with open(DATA, encoding="utf-8") as f:
            return json.load(f)
    return {}

def save(data):
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def streak(days):
    s, d = 0, date.today()
    if d.isoformat() not in days:
        d -= timedelta(days=1)
    while d.isoformat() in days:
        s += 1
        d -= timedelta(days=1)
    return s

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("name"); a.add_argument("url")
    d = sub.add_parser("done"); d.add_argument("name")
    sub.add_parser("list")
    s = sub.add_parser("streak"); s.add_argument("name")
    args = p.parse_args()
    data = load()
    if args.cmd == "add":
        data.setdefault(args.name, {"url": args.url, "days": []})
        data[args.name]["url"] = args.url
    elif args.cmd == "done":
        task = data.setdefault(args.name, {"url": "", "days": []})
        today = date.today().isoformat()
        if today not in task["days"]:
            task["days"].append(today)
        print(f"{args.name}: streak {streak(task['days'])} day(s)")
    elif args.cmd == "list":
        today = date.today().isoformat()
        for name, task in sorted(data.items()):
            mark = "done" if today in task["days"] else "pending"
            print(f"[{mark}] {name}  streak={streak(task['days'])}  {task['url']}")
        if not data:
            print("No tasks yet.")
    elif args.cmd == "streak":
        task = data.get(args.name)
        if not task:
            sys.exit(f"Unknown task: {args.name}")
        print(streak(task["days"]))
    save(data)

if __name__ == "__main__":
    main()
