# daily-checkin-tracker

A tiny, dependency-free Python CLI to track daily check-in tasks across web3 and AI platforms. Never miss a streak again.

## Features
- Add tasks with a name and URL
- Mark today's check-in done
- See current streak and missed days
- Data stored locally in ~/.daily-checkin.json

## Usage
```bash
python tracker.py add "Example" https://example.com
python tracker.py done "Example"
python tracker.py list
python tracker.py streak "Example"
```

## License
MIT
