# Linux, Shell & Bash

## What It Is and Why It Matters

Linux is an open-source operating system kernel and, by extension, the family of distributions (Ubuntu, Debian, RHEL, Amazon Linux, and others) built around it. It is not an exaggeration to say that modern data and ML infrastructure *is* Linux: the overwhelming majority of cloud servers, every major container image, Hadoop and Spark clusters, GPU training machines, and managed services like Databricks and SageMaker all run Linux underneath. macOS ships with a Unix-compatible shell, and Windows users reach Linux daily through WSL, Docker, and remote servers — so even if your laptop is not Linux, your production environment almost certainly is.

The **shell** is the text-based program that interprets your commands and talks to the operating system on your behalf. **Bash** (Bourne Again SHell) is the most common shell; a **terminal** is just the window displaying it. When you SSH into an EC2 instance, `kubectl exec` into a container, or open a notebook terminal on a JupyterHub server, you are dropped into a shell.

Why does this matter for you specifically? Because the moment anything goes wrong — an Airflow task fails at 3 a.m., a training run eats all GPU memory, a CSV is malformed in row 4,000,001 — the fix happens in a shell on a Linux box. Data engineers live in cron schedules and log files. AI engineers babysit multi-day GPU jobs over SSH. Data scientists prototype on remote servers where the data actually lives. Fluency here is the difference between being blocked and being dangerous.

## Core Concepts

**Filesystem hierarchy.** Linux organizes everything under a single root, `/` — there are no drive letters. The layout is standardized (the Filesystem Hierarchy Standard), so the same mental map works on any server:

| Directory | Purpose | Why you care |
|---|---|---|
| `/etc` | System-wide configuration files | Service configs, `crontab`, host settings |
| `/var` | Variable data that grows at runtime | Logs live in `/var/log` — your first stop when debugging |
| `/home` | Per-user home directories | Your dotfiles, virtualenvs, SSH keys |
| `/tmp` | Temporary files, cleared according to system policy | Scratch space; never assume anything here is durable |
| `/opt` | Optional/third-party software | Vendor tools, custom installs |
| `/usr`, `/bin`, `/sbin` | Programs and system binaries | Where installed executables live |
| `/proc` | Virtual view of kernel/process state | `/proc/cpuinfo`, `/proc/meminfo` for quick hardware checks |

**Permissions.** Every file and directory has an owner, a group, and a permission set for *owner / group / others*, each expressed as `r` (read, 4), `w` (write, 2), `x` (execute, 1). `ls -l` shows them as a string like `-rwxr-x---`. Numeric (octal) notation sums the bits: `755` = owner rwx, group rx, others rx; `600` = owner rw only (what your SSH private key must be). `chmod` changes permissions; `chown` changes ownership. For directories, `x` means "may enter," which trips up many beginners.

**Users and sudo.** Linux is multi-user by design. The **root** user can do anything; everyone else should not be able to. `sudo` ("superuser do") runs one command with elevated privileges and is the auditable, sanctioned way to administer a system. On cloud VMs you typically log in as an unprivileged user (`ubuntu`, `ec2-user`) and `sudo` as needed.

**Processes.** A process is a running instance of a program, identified by a PID. Processes form a tree (`init`/`systemd` is PID 1), have states (running, sleeping, zombie), and consume CPU and memory that you inspect with `ps` and `top`. Every data job, notebook kernel, and training run is just a process you can observe and signal.

**Environment variables and PATH.** Environment variables are key-value pairs inherited by child processes — `HOME`, `USER`, and critically `PATH`, the colon-separated list of directories the shell searches when you type a command. If `python` "is not found," the real problem is that its directory is not in `PATH`. Secrets and configuration (database URLs, API keys) are conventionally passed to programs as environment variables.

**Streams, pipes, and redirection.** Every process has three standard streams: **stdin** (input, fd 0), **stdout** (normal output, fd 1), and **stderr** (error output, fd 2). The pipe operator `|` connects one command's stdout to the next command's stdin; `>` redirects stdout to a file (overwriting), `>>` appends, `2>` captures errors, and `2>&1` merges stderr into stdout. This single idea — small tools composed through streams — is the Unix philosophy and the reason shell one-liners can outperform a page of Python for quick exploration.

**Exit codes.** Every command returns an integer exit code: `0` means success, anything else means failure. Check the last one with `echo $?`. Exit codes are how cron, CI systems, and orchestrators like Airflow decide whether a job succeeded — a script that prints an error but exits 0 will look "green" to your scheduler.

## Hands-On Essentials

### Navigation and File Operations

| Command | What it does | Common flags / examples |
|---|---|---|
| `pwd` | Print current directory | `pwd` |
| `ls` | List files | `ls -lah` (long, human sizes, hidden files) |
| `cd` | Change directory | `cd -` (previous dir), `cd ~` (home) |
| `find` | Search for files | `find /var/log -name "*.log" -mtime -1` |
| `cp` | Copy files/dirs | `cp -r data/ backup/` |
| `mv` | Move or rename | `mv old.csv new.csv` |
| `rm` | Delete | `rm -rf build/` — irreversible, see pitfalls |
| `mkdir` | Create directories | `mkdir -p a/b/c` (create parents) |
| `touch` | Create empty file / update mtime | `touch marker.done` |
| `ln` | Create links | `ln -s /data/v3/current current` (symlink) |

### Viewing Files

| Command | Use it for |
|---|---|
| `cat` | Dump small files; concatenate |
| `less` | Page through large files interactively (`/` to search, `q` to quit) |
| `head -n 100` | First N lines — inspect a schema fast |
| `tail -n 50` | Last N lines — see the freshest log entries |
| `tail -f` | Follow a growing file — watch a job's log live |

### Text Processing — the everyday toolkit

```bash
grep "ERROR" app.log              # lines containing ERROR
grep -i "error" app.log           # case-insensitive
grep -c "ERROR" app.log           # count matches;  -v inverts,  -r recurses,  -n numbers

awk '{print $1, $4}' access.log   # print columns 1 and 4 (whitespace-split)
awk -F',' '$3 > 100' sales.csv    # filter CSV rows where column 3 > 100
awk '{sum += $2} END {print sum}' numbers.txt   # running total

sed 's/foo/bar/g' file.txt        # replace all foo with bar (prints to stdout)
sed -i.bak 's/http:/https:/g' urls.txt   # in-place edit, keep .bak backup

cut -d',' -f1,3 data.csv          # columns 1 and 3 of a CSV
sort -nrk2 counts.txt             # numeric sort, reverse, on column 2
sort file | uniq -c | sort -nr    # the classic "top values" pipeline
wc -l events.jsonl                # line count — "how many records?"
tr ',' '\t' < data.csv            # translate commas to tabs
find . -name "*.tmp" | xargs rm   # feed file list to another command
```

### Composing Pipes

The power is in composition — each tool does one thing, and `|` chains them:

```bash
# Top 10 most frequent HTTP status codes in a web log
awk '{print $9}' access.log | sort | uniq -c | sort -nr | head

# Find the 5 largest directories under /data
du -sh /data/* | sort -rh | head -5

# Count distinct users who hit errors today
grep "$(date +%F)" app.log | grep ERROR | cut -d' ' -f4 | sort -u | wc -l
```

A pipe stages work left to right: read it aloud as "take X, then Y, then Z."

### Compression and Archives

```bash
tar -czf logs.tar.gz logs/     # create gzipped archive (c=create, z=gzip, f=file)
tar -xzf logs.tar.gz           # extract it
gzip big.csv                   # compress in place -> big.csv.gz;  gunzip reverses it
zip -r report.zip report/      # zip for Windows colleagues;  unzip to extract
```

### Permissions

```bash
chmod 755 run_pipeline.sh      # rwxr-xr-x — make a script executable
chmod 600 ~/.ssh/id_ed25519    # private keys must be owner-only
chmod u+x script.sh            # symbolic: add execute for the owner
chown -R airflow:airflow /opt/dags   # change owner and group recursively
```

### Process Management

| Command | Purpose |
|---|---|
| `ps aux` | Snapshot of all processes (`ps aux \| grep python`) |
| `top` / `htop` | Live CPU/memory dashboard; `htop` is friendlier |
| `kill PID` | Send SIGTERM (polite stop); `kill -9 PID` forces it |
| `killall python` | Kill by process name |
| `jobs`, `bg`, `fg` | Manage jobs within the current shell |
| `nohup cmd &` | Keep running after you log out, output to `nohup.out` |

### Disk and Memory

```bash
df -h          # filesystem usage — is the disk full? (frequent job-failure cause)
du -sh /data/* # what is eating the space?
free -h        # RAM and swap usage
```

### Networking and File Transfer

```bash
ping -c 3 db.internal                 # is the host reachable?
curl -I https://api.example.com       # fetch headers — quick health check
curl -s https://api.example.com/v1/status | jq .   # API call from the shell
wget https://example.com/big.tar.gz   # download a file
ss -tlnp                              # which ports are listening (modern netstat)
scp file.csv user@host:/data/incoming/           # copy over SSH
rsync -avz --progress data/ user@host:/data/     # efficient, resumable sync
```

Prefer `rsync` over `scp` for anything large or repeated: it transfers only deltas, resumes interrupted transfers, and shows progress.

### SSH — your lifeline to remote machines

```bash
ssh-keygen -t ed25519 -C "you@company.com"   # generate a key pair
ssh-copy-id user@gpu-box                     # install your public key on the server
ssh user@gpu-box                             # key-based authentication from now on
```

A `~/.ssh/config` file turns long commands into short names:

```sshconfig
Host gpu-box
    HostName 10.20.30.40
    User ubuntu
    IdentityFile ~/.ssh/id_ed25519
    LocalForward 8888 localhost:8888   # tunnel a remote Jupyter to your laptop

Host bastion
    HostName bastion.company.com
    User deploy
```

Now `ssh gpu-box` connects and forwards port 8888, so `localhost:8888` in your browser is the Jupyter server running on the remote machine.

### Package Managers

Debian/Ubuntu use **apt**; RHEL-family systems use **yum** or its successor **dnf**:

```bash
sudo apt update && sudo apt install -y htop tmux jq   # Debian/Ubuntu
sudo dnf install -y htop tmux                         # Fedora/RHEL/Rocky
```

### Bash Scripting Essentials

```bash
#!/usr/bin/env bash          # shebang: which interpreter runs this file
set -euo pipefail            # exit on error, undefined vars, failed pipes

NAME="${1:-world}"           # variable with default value
echo "Hello, ${NAME}"

for f in data/*.csv; do      # loop over files
    echo "Processing ${f}"
done

if [[ -s "${f}" ]]; then     # conditional: file exists and is non-empty
    wc -l "${f}"
else
    echo "WARN: ${f} is empty" >&2
fi

greet() {                    # functions take positional args too
    echo "Hi, $1"
}

echo "args: $#, all: $*"     # $# = arg count, $@ / $* = all args, $1 = first
```

`set -euo pipefail` is a useful default: `-e` exits after many unhandled command failures, `-u` treats unset variables as errors, and `pipefail` makes a pipeline fail if *any* stage fails (by default only the last command's exit code counts). `-e` has exceptions in conditionals, command substitutions, and other shell contexts, so it is not a substitute for explicit checks around operations that require cleanup or a custom error message.

### Cron — scheduled execution

Cron runs commands on a schedule. Edit your personal schedule with `crontab -e`. The five fields are `minute hour day-of-month month day-of-week`:

```cron
# Every day at 02:30 — nightly ingest
30 2 * * * /opt/jobs/ingest.sh >> /var/log/ingest.log 2>&1

# Every 15 minutes — heartbeat check
*/15 * * * * /opt/jobs/healthcheck.sh

# Mondays at 06:00 — weekly model refresh
0 6 * * 1 /opt/jobs/retrain.sh >> /var/log/retrain.log 2>&1
```

Always redirect output to a log file (including stderr via `2>&1`) — otherwise failures vanish silently.

### Mini-Script 1: Log Analyzer

```bash
#!/usr/bin/env bash
# log_report.sh — summarize an application log
set -euo pipefail

LOG="${1:?usage: log_report.sh <logfile>}"

echo "=== Error counts by level ==="
grep -oE '\[(INFO|WARN|ERROR|FATAL)\]' "$LOG" | sort | uniq -c | sort -nr

echo "=== Top 5 error messages ==="
grep '\[ERROR\]' "$LOG" | cut -d']' -f2- | sort | uniq -c | sort -nr | head -5

echo "=== Errors per hour ==="
grep '\[ERROR\]' "$LOG" | awk '{print substr($1, 1, 13)}' | sort | uniq -c
```

### Mini-Script 2: Scheduled Data Ingest

```bash
#!/usr/bin/env bash
# ingest.sh — pull daily extract, validate, load, and archive
set -euo pipefail

DATE="$(date +%F)"
SRC="https://vendor.example.com/exports/orders_${DATE}.csv.gz"
DEST="/data/raw/orders_${DATE}.csv.gz"
ARCHIVE_DIR="/data/archive"
LOG="/var/log/ingest.log"
: "${WAREHOUSE_DSN:?set WAREHOUSE_DSN through the job's secret configuration}"

mkdir -p "$(dirname "$DEST")" "$ARCHIVE_DIR"

echo "[$(date -Is)] starting ingest for ${DATE}" >> "$LOG"

curl --fail --show-error --silent "$SRC" --output "$DEST"

# Sanity check: refuse to load an empty or truncated file
if [[ $(zcat "$DEST" | wc -l) -lt 2 ]]; then
    echo "[$(date -Is)] FATAL: file looks empty" >> "$LOG"
    exit 1
fi

FILE_SIZE="$(du -h "$DEST" | cut -f1)"
zcat "$DEST" | psql "$WAREHOUSE_DSN" -c "\copy staging.orders FROM stdin CSV HEADER"
mv "$DEST" "$ARCHIVE_DIR/"
echo "[$(date -Is)] done size=${FILE_SIZE} archive=${ARCHIVE_DIR}/$(basename "$DEST")" >> "$LOG"
```

### Mini-Script 3: Watchdog for a Long-Running Job

```bash
#!/usr/bin/env bash
# watchdog.sh — restart train.py if it died; run from cron every 5 min
set -euo pipefail

if ! pgrep -f "train.py" > /dev/null; then
    echo "[$(date -Is)] train.py not running — restarting" >> /var/log/watchdog.log
    cd /opt/training && nohup python train.py >> /var/log/train.log 2>&1 &
fi
```

## Role-Specific Applications

### For Data Engineers

Your day is orchestration, logs, and moving bytes. Cron (or systemd timers) schedules the jobs Airflow doesn't; when a DAG task fails, the real error is often in a log on a worker node: `tail -f` the relevant log, `grep -n ERROR` around the failure window, and check `df -h` when disk pressure is plausible. Use `rsync -av` to backfill data between servers and `scp` for one-off pulls. Debug a failed job by re-running its exact command manually with `bash -x` (trace mode) to see each line as it executes, and remember that cron runs with a minimal environment: a script that works in your shell may fail because `PATH` or an expected credential is missing. Define non-secret configuration explicitly and inject secrets through a protected environment file, service manager, or secrets system; do not paste secrets into the script.

### For AI Engineers

GPU machines are just Linux servers with expensive passengers. `nvidia-smi` is your dashboard — GPU utilization, memory per process, temperature — and `watch -n 2 nvidia-smi` refreshes it live. Long training runs must survive your SSH session: launch them inside **tmux** (`tmux new -s train`, detach with `Ctrl-b d`, reattach with `tmux attach -t train`) or under `nohup ... &`, because a dropped laptop connection otherwise kills your run. On a fresh cloud VM, your setup ritual is apt packages, a Python environment, and pulling code with git — script it once as `bootstrap.sh` so every new instance is reproducible. During training, monitor with `tail -f logs/train.log`, watch RAM with `free -h` (data loaders balloon), and clean up zombie GPU processes with `kill` when memory doesn't free after a crash.

### For Data Scientists

Before pandas, the shell is your fastest profiling tool. On a remote Jupyter server, open a terminal (or use `!` cell magics) and explore data too big to load blindly: `head -5 huge.csv` shows the schema, `wc -l` counts records, `shuf -n 1000 huge.csv > sample.csv` draws a random sample small enough for local iteration. Quick exploration without loading anything: `awk -F',' '{print $7}' events.csv | sort | uniq -c | sort -nr | head` gives you the top values of a categorical column in seconds on a 50 GB file. Reach remote notebooks through SSH port forwarding (`ssh -L 8888:localhost:8888` or the `LocalForward` config shown earlier), and use `rsync` to pull result files and figures back to your laptop.

## Common Pitfalls and Best Practices

- **`rm -rf` is irreversible.** There is no trash bin. Validate the resolved target before deleting and make required variables fail closed, for example `target="${TARGET_DIR:?TARGET_DIR is required}"`. Avoid composing destructive targets from unchecked variables or globs; use `rm -i` for interactive confirmation when practical.
- **Spaces in filenames break unquoted code.** `for f in $(ls)` splits on whitespace; iterate with globs (`for f in *.csv`) or `find ... -print0 | xargs -0` instead. Better: don't create files with spaces in the first place.
- **Always quote variable expansions.** Write `"$file"`, not `$file`. Unquoted variables undergo word-splitting and glob expansion, turning one filename into several arguments.
- **Don't run as root.** One typo as root is a system-destroying typo. Work as a normal user, `sudo` per command, and never run pipelines as root "for convenience" — it also creates root-owned files that break everything downstream.
- **Use strict mode deliberately.** `set -u` and `pipefail` prevent common silent failures, while `set -e` is helpful but has context-dependent behavior. Add explicit error handling where cleanup, retries, or diagnostics matter.
- **Cron has a minimal environment.** Use absolute paths where ambiguity is costly, define `PATH` explicitly, inject secrets through protected configuration, and route stdout/stderr to a monitored destination.
- **Test destructive one-liners read-only first.** Run the `find` or `grep` half of a pipeline and eyeball the output before piping it into `xargs rm`.

## Go Deeper

- [The Missing Semester of Your CS Education (MIT)](https://missing.csail.mit.edu) — a free course covering shell, scripting, Vim, and related command-line tools.
- [The Linux Command Line — William Shotts](https://linuxcommand.org) — a complete, free online book that takes you from `ls` to writing real shell programs.
- [explainshell](https://explainshell.com) — paste any shell command and get each flag and argument explained from the man pages.
- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/) — the authoritative specification of bash behavior; dry but definitive.
- [man7.org Linux man pages](https://man7.org/linux/man-pages/) — the canonical, searchable web version of the manual pages for every command and syscall.
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/) — a hands-on wargame that teaches shell skills by making you SSH in and solve progressively harder levels.

## Practice Checklist

- [ ] Navigate a filesystem with `cd`, `ls -lah`, and `find`, and locate the three largest files under your home directory.
- [ ] Create a script, make it executable with `chmod 755`, and run it via both `./script.sh` and `bash script.sh`.
- [ ] Build a three-stage pipe (e.g., `grep | sort | uniq -c | sort -nr`) that ranks error messages in a real log file.
- [ ] Sample 1,000 random lines from a large file with `shuf` and inspect the header with `head`.
- [ ] Generate an SSH key pair, install it on a remote machine with `ssh-copy-id`, and add a named host to `~/.ssh/config`.
- [ ] Start a long-running command inside `tmux`, detach, log out, log back in, and reattach to find it still running.
- [ ] Write a script with `set -euo pipefail`, a loop, a conditional, and at least one function; pass it an argument with `$1`.
- [ ] Schedule the script with `crontab -e` to run every 15 minutes and verify its output in a log file.
- [ ] Use `rsync -avz` to mirror a directory to (or from) a remote server, then re-run it and observe that only changes transfer.
- [ ] Kill a runaway process three ways: `Ctrl-C` in the foreground, `kill PID`, and `kill -9 PID` — and explain the difference.

<!-- chapter-nav:start -->
---

[← Previous: IDEs and Code Editors](02-ides-editors.md) · [Contents](../README.md) · [Next: Git & Bitbucket →](04-git-bitbucket.md)
<!-- chapter-nav:end -->
