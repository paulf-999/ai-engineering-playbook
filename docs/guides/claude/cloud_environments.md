# ☁️ Cloud Environments

**Purpose:** how to set up a Claude Code cloud environment, the saved settings for sessions that run on Anthropic's machines, for engineers working on a dbt, Snowflake, Airflow or Terraform repo.

**Status:** draft. The [setup script](cloud_environments/cloud_environment_setup.sh) has been tested in an Ubuntu 24.04 container, but not yet in a real cloud session.

Anthropic's [cloud environments page](https://code.claude.com/docs/en/cloud-environments) is the full reference, and wins where this guide differs. It also covers environments an organisation shares or hosts itself, which this guide doesn't.

| Setting | What to Choose |
|---|---|
| 🌐 [Network access](#-network-access) | **Limited**, plus your Snowflake host |
| 🛠️ [Setup script](#️-setup-script) | The template, with your project's versions |
| 🔑 [Environment variables](#-secrets) | Plain settings, and no secrets where you can avoid it |

## 👣 Create One

1. At [claude.ai/code](https://claude.ai/code), start a new session and select the first control in the row under the message box.
2. Select **New environment**. If you don't see it, open the **Environments** submenu first.
3. Fill in the three settings above yourself, or select **Set up with Claude** and describe what the repo needs.
4. Go through the [checklist](#-check-before-you-accept), then select **Add environment**, or accept the card Claude shows.
5. Start a session and [check it works](#-check-it-works).

To change one later, hover over its row in the same menu and select the settings icon.

## 🌐 Network Access

Keep the default, **Limited** with **Allow package managers** checked. It reaches everything the setup script downloads, but not the hosts below. Add the ones you need to **Allowed domains**, one per line:

| Host | Needed For |
|---|---|
| ❄️ `<account>.snowflakecomputing.com` | Any dbt command that connects to Snowflake |
| 📦 `hub.getdbt.com` | `dbt deps`, to look up packages, though [downloading them may still fail](#-downloads-from-github) |
| 🏗️ `registry.terraform.io` | `terraform init`, to look up providers and modules, with the same caveat |

- 🚫 **Full Access:** avoid it, since it lets a session send data to any domain.
- 🧱 **Blocked Host:** `curl` reports `CONNECT tunnel failed, response 403`, so check the host is listed.

### 📦 Downloads from GitHub

Cloud sessions [refuse GitHub source archives](https://code.claude.com/docs/en/cloud-environments#github-proxy) with a 403, unless the repo they come from is attached to the session. Nobody has tested these in a cloud session yet:

- 📦 **dbt Packages:** expect `dbt deps` to fail for packages from dbt's hub, since dbt downloads them as source archives.
- 🏗️ **Terraform Providers and Modules:** some, such as Snowflake's provider, also download from GitHub. Providers come as release files, which the docs don't say are refused, so try `terraform init` early.

If a download is refused, attach its repo to the session, or keep that work on your own machine.

## 🛠️ Setup Script

A setup script is a bash script that installs tools before Claude starts. It runs as root on Ubuntu 24.04.

Copy [`cloud_environment_setup.sh`](cloud_environments/cloud_environment_setup.sh) into the **Setup script** box, then change the versions at the top to match your project:

| Tools | If One Fails to Install |
|---|---|
| 🔴 Terraform, and dbt with its Snowflake adapter | The script stops with an error |
| 🟡 SQLFluff, pre-commit and ShellCheck | The script warns and carries on |
| ⚪ Airflow, which is off until you set `AIRFLOW_VERSION` | The script warns and carries on |

- 💥 **If the Script Fails:** the session either doesn't start, or starts without the missing tool, so never assume a session that started has everything.
- 📄 **One File Only:** the box holds a single script, so it can't load others from your machine.
- 🙈 **No Environment Variables:** they aren't set until after it runs, so put any value it needs in the script, but never a secret.
- 🧹 **SQLFluff:** it comes without its dbt templater, which needs your dbt project and a profile.

### 🪝 Setup Script or SessionStart Hook

A SessionStart hook is a command in the repo's `.claude/settings.json` that runs each time a session starts.

| | Setup Script | SessionStart Hook |
|---|---|---|
| 🎯 **Use It For** | Tools the machine lacks, such as Terraform | Project setup wanted everywhere, such as `pre-commit install` |
| ⏱️ **Runs** | Before Claude starts, unless a cached copy exists | After Claude starts, in every session, including resumed ones |
| 📍 **Where** | Cloud sessions only | Cloud and local sessions |
| 🚫 **Skipped In** | – | Sessions with several repos, and a claude.ai project's cloud threads |

To make a hook do nothing on your own machine, exit early unless `CLAUDE_CODE_REMOTE` is `true`.

### 💾 Caching

If the script finishes within about five minutes, Anthropic saves the machine's disk and later sessions start from that copy, skipping the script. A slower script isn't cached.

- 🔄 **Runs Again:** when you change the script or the allowed hosts, or after about two days.
- 🔌 **Not Kept:** anything that was only running, such as a database, so start those in each session.

## 🔑 Secrets

- 👀 **Environment Variables:** anyone who uses the environment can read them, and so can the commands Claude runs.
- 🔐 **Network Secrets:** prefer these for an API key. The key stays off the machine, and is added to requests for the hosts you list. Add them by editing the environment once it exists.
- ❄️ **Snowflake:** nobody has tested a network secret with dbt's Snowflake login. If yours has to be an environment variable, use a login made only for this, with a role limited to development data.
- 🐙 **GitHub:** add no token, since a proxy signs in to GitHub for you.

## ✅ Check Before You Accept

Check these whether you filled in the settings or Claude proposed them:

- [ ] Network access is **Limited**, and you can say why each extra host is there.
- [ ] You've read the whole setup script, since it runs as root.
- [ ] Its versions match your project's.
- [ ] No key, token or password is in the script.
- [ ] Any credential in the environment variables is limited to development data.

## 🔍 Check It Works

Ask Claude in a new session:

```text
Run these and show me the output: terraform version, dbt --version, sqlfluff --version,
pre-commit --version and shellcheck --version. Then run: command -v terraform dbt
```

If you set `AIRFLOW_VERSION`, ask for `airflow version` too.

Each should print the version in your script, though ShellCheck leaves off the last number of its package version. If a tool is missing, add `set -x` at the top of the script to show which command failed, then start a new session.
