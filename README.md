# my_ddns
Open Source DDNS, with connectors

## Requirements

- Python 3^
- pip

## Installation

Use pip and the requirements.txt file

## Usage

Select a connector with `--type=power_dns`, `--type=miab` or `--type=cloudflare`.
With no arguments, `main.py` reads `key=value` lines from `./config.txt` instead.

PowerDNS command example:
`python3 main.py --type=power_dns --domain="test.exemple.org." --instance-url="https://pdns.exemple.org" --zone="exemple.org" --user="user" --api-key="some_api_key"`

The script checks for IP changes immediately, then waits 300 seconds (5 minutes) between checks by default.
To check every 15 minutes, add `--update-interval=900` to the command line or put
`update-interval=900` on its own line in `config.txt` when running without arguments.
Use a positive whole number of seconds.

## Running with systemd

The example [my_ddns.service](my_ddns.service) assumes a root-owned checkout in
`/opt/my_ddns`, a dedicated unprivileged `my_ddns` user and group, and Python
3.10 or newer with the dependencies installed. If you use a virtual environment,
replace `/usr/bin/python3` in `ExecStart` with its absolute Python path under
`/opt/my_ddns` (the service cannot access home directories).

Create `/etc/my_ddns/config.txt` owned by `root:my_ddns` with mode `0640`.
The service runs without arguments, so it reads `config.txt` from its working
directory instead of exposing credentials on the command line. For example,
replace these PowerDNS settings with your own:

```ini
type=power_dns
domain=home.example.org.
instance-url=https://pdns.example.org
zone=example.org
user=ddns
api-key=replace-me
```

From the checkout, run as root to install and start the service:

```sh
install -m 0644 my_ddns.service /etc/systemd/system/my_ddns.service
systemctl daemon-reload
systemctl enable --now my_ddns.service
```

Check the logs with `journalctl -u my_ddns.service`. After editing `config.txt`,
run `systemctl restart my_ddns.service` to reload the settings.

## Compatibility

You will find [here](compatibility.md) the basic compatibility list, with a little part of roadmap