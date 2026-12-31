# Plan B: running the bot on a small server

**Status: not needed now.** The bot runs on GitHub Actions, free because this repository is public. This is the plan if
that ever changes (GitHub limits the workflow, changes its prices, or the repository has to become private). It has
not been tried on a real server yet: allow about an hour, and do it when no draft is waiting for approval.

## What changes

| | GitHub Actions (now) | Server |
| --- | --- | --- |
| Cost | $0 | about $12 a month (Amazon Lightsail, 2 GB memory; [prices](https://aws.amazon.com/lightsail/pricing)) |
| Reading Publish taps | nearly all the time, in 5-minute runs | all the time, with a few seconds between runs |
| Upkeep | none | system updates, a look now and then that it runs |
| Memory (`state.json`) | private `-state` repository | the same repository |
| Claude, Telegram, Facebook | | no change |

2 GB because the picture cards are drawn with Chrome; the 0.5 and 1 GB servers may run out of memory.
The manual tools in the Actions tab (edit a post, draft from a link, checks) stay on GitHub and keep working: both
sides save to the same state repository, and `save_state.sh` merges their changes.

## The one rule

**Only one place may run `tick` at a time.** Two would read each other's Publish taps and could post twice. So GitHub
is switched off before the server is switched on, and the other way round when going back.

## 1. Create the server

Lightsail → Create instance → region Montreal (Canada Central) → Linux, **Ubuntu 24.04** (the code needs Python 3.12
or newer) → the 2 GB plan. In Networking, leave only SSH open: the bot only makes outgoing connections.

```bash
sudo apt-get update && sudo apt-get upgrade -y
sudo apt-get install -y git python3 fonts-noto-color-emoji unattended-upgrades
# Chrome itself, not Ubuntu's "chromium" (a snap, which often fails when started by a service)
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo apt-get install -y ./google-chrome-stable_current_amd64.deb
sudo useradd --system --create-home --shell /bin/bash autoposter
```

## 2. Get the code and the memory

Make a key for the private state repository only:

```bash
sudo -u autoposter mkdir -p -m 700 /home/autoposter/.ssh
sudo -u autoposter ssh-keygen -t ed25519 -N "" -f /home/autoposter/.ssh/id_ed25519
sudo cat /home/autoposter/.ssh/id_ed25519.pub
```

Add the printed line in the **state** repository: Settings → Deploy keys → Add, with "Allow write access". Then:

```bash
sudo -iu autoposter
git clone https://github.com/hitechparadigm/community-ai-autoposter.git bot
git clone git@github.com:hitechparadigm/community-ai-autoposter-state.git bot/.state
exit
```

## 3. Add the keys

GitHub never shows saved secrets again, so take them from where they were created (Claude Console, @BotFather, the
Facebook app) or make new ones. A new Telegram token stops the old one at once: update the GitHub secret too, because
the manual tools use it.

```bash
sudo install -m 600 /dev/null /etc/autoposter.env
sudo nano /etc/autoposter.env
```

```ini
ANTHROPIC_API_KEY=
TELEGRAM_BOT_TOKEN=
TELEGRAM_ADMIN_ID=
TELEGRAPH_TOKEN=
FACEBOOK_PAGE_ID=
FACEBOOK_PAGE_TOKEN=
```

## 4. The service

`sudo nano /usr/local/bin/autoposter-run`:

```bash
#!/usr/bin/env bash
# One run of the bot: newest code and memory, the tick, save the memory. systemd starts it again when it ends.
cd /home/autoposter/bot || exit 1
bash save_state.sh   # anything a crashed run left unsaved
git pull -q --ff-only || echo "Could not update the code; using the current version"
git -C .state pull -q --rebase ||
  { git -C .state rebase --abort 2>/dev/null; echo "Could not read the memory; trying again"; sleep 60; exit 1; }
python3 bot.py tick
code=$?
bash save_state.sh || code=1
exit $code
```

`sudo nano /etc/systemd/system/autoposter.service`:

```ini
[Unit]
Description=Ukrainian Canada autoposter
After=network-online.target
Wants=network-online.target
StartLimitIntervalSec=0

[Service]
User=autoposter
EnvironmentFile=/etc/autoposter.env
Environment=PYTHONUNBUFFERED=1
ExecStart=/bin/bash /usr/local/bin/autoposter-run
Restart=always
RestartSec=5
RuntimeMaxSec=1800

[Install]
WantedBy=multi-user.target
```

Test the connections (posts nothing), without starting the service:

```bash
sudo systemctl daemon-reload
sudo systemd-run --pipe --wait -p User=autoposter -p EnvironmentFile=/etc/autoposter.env \
  -p WorkingDirectory=/home/autoposter/bot python3 bot.py check
```

## 5. Switch over

1. cron-job.org: turn off the job that starts Tick.
2. GitHub → Actions → "Tick (every 5 minutes)" → ⋯ → **Disable workflow**.
3. Wait until the run in progress has finished (up to 5 minutes, longer if it is writing a draft).
4. On the server: `sudo systemctl enable --now autoposter`
5. Watch it: `journalctl -u autoposter -f`. Wait for the next scheduled draft, check that its picture card arrived,
   publish it, and look at it in Telegram and on Facebook.

## Going back to GitHub

1. `sudo systemctl disable --now autoposter`
2. Enable the Tick workflow and the cron-job.org job again.
3. When a day has passed without problems, delete the Lightsail server so it stops costing money.

## Afterwards

- **It stopped?** GitHub's failure emails won't cover the server. `systemctl status autoposter` shows it; the first sign
  is that no digest arrives in the morning.
- **Updates:** new code from `main` is used from the next run, as on GitHub. Security updates install themselves;
  restart the server about once a month.
