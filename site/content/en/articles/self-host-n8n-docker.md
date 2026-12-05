---
id: n8n-docker
title: n8n Docker Setup: Self-Host It Without Leaving the Door Open
seo_title: n8n Docker: A Safe Self-Hosting Checklist
description: Self-host n8n with Docker: local-only port, persistent volume, encryption key, backups, updates and what changes before you put it on the internet.
order: 240
category: workflows
tags: n8n|Docker|self-hosting
tagkeys: n8n|docker|self-hosting
flow: Install Docker>Bind to localhost>Create owner>Back up>Update
glance: Local address=localhost:5678|Data lives in=n8n_data volume|Before updating=full backup
anchors: n8n Docker|self-host n8n|n8n Docker install|n8n backup
sources: n8n: Install with Docker|https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker;;n8n: Docker Compose on a server|https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose;;n8n: Back up and restore|https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore;;n8n: Update n8n|https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/update-n8n;;n8n: Security checklist|https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/security-checklist;;n8n: Set a custom encryption key|https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/set-a-custom-encryption-key;;n8n: Security audits|https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/run-security-audits;;Docker: Port publishing|https://docs.docker.com/engine/network/port-publishing/;;Docker: Volumes|https://docs.docker.com/engine/storage/volumes/;;Docker: Packet filtering and firewalls|https://docs.docker.com/engine/network/packet-filtering-firewalls/
related: n8n-tutorial-beginners, n8n-vs-zapier-make, api-key-safety, webhook
level: Beginner
value: A safety-first reading of the official Docker steps: localhost binding, volume backup, key handling and a clear list of what was changed from the official command.
format: checklist
opening: answer-first
date: 2026-12-05
publish_at: 2099-01-01T00:00
verified: 2026-12-05
---

To self-host n8n safely with Docker on your own computer, keep its data in a named volume, publish the port on `127.0.0.1` only, create the owner account right away, and take a backup before every update. To put it on the internet, use the official Docker Compose setup with HTTPS instead of a bare `docker run`.

I did not run any command on this page. They come from the n8n and Docker documentation, and each change I made to them is labelled. Check the linked pages first, because both products change.

## Decide whether self-hosting suits you

n8n's [Docker Compose guide](https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose) says self-hosting needs knowledge of servers, containers, security and n8n configuration. It recommends self-hosting for expert users and warns that mistakes can lead to data loss, security problems and downtime. If that sounds like too much, n8n points you to its hosted cloud service.

A fair middle path is to learn on your own machine first. Nothing is reachable from outside, and you can delete everything and start again. If you have never built a flow, try the [first n8n workflow tutorial](@guide:n8n-tutorial-beginners) once you are running. If you are still choosing a tool, read [n8n vs Zapier vs Make](@guide:n8n-vs-zapier-make).

| Where it runs | What you manage | Suitable for |
| --- | --- | --- |
| Your own computer, local port only | Docker, backups, updates | Learning, manual tests |
| Linux server with a domain and HTTPS | All of the above plus DNS, firewall, certificates | Webhooks and always-on schedules |
| Hosted n8n | Your workflows and accounts | People who do not want to run servers |

## The local install, step by step

Install Docker first. n8n's [install page](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker) lists Docker Desktop for Mac, Windows and Linux, or Docker Engine with Compose on Linux. That page is currently marked as outdated and refers readers to Docker Compose as the recommended method, so treat the single command below as a learning setup.

The commands on this page use bash or zsh syntax; PowerShell needs different line breaks. Replace `<YOUR_TIMEZONE>` with a time zone name such as `Europe/Berlin`:

```bash
docker volume create n8n_data

docker run -d --restart unless-stopped \
 --name n8n \
 -p 127.0.0.1:5678:5678 \
 -e GENERIC_TIMEZONE="<YOUR_TIMEZONE>" \
 -e TZ="<YOUR_TIMEZONE>" \
 -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true \
 -v n8n_data:/home/node/.n8n \
 n8nio/n8n
```

Then open `http://localhost:5678` and complete the owner setup screen.

Two things differ from the official command. The official one uses `-it --rm`, which runs in your terminal and removes the container when it stops. I replaced that with `-d --restart unless-stopped` so it runs in the background. I also added `127.0.0.1:` in front of the port.

That second change matters. Docker's [port publishing page](https://docs.docker.com/engine/network/port-publishing/) says publishing a port is insecure by default, because it becomes reachable from outside the host. With the localhost address, only the host itself can reach it. The same page notes a weakness in Docker releases older than 28.0.0, where machines on the same network segment could still connect, so keep Docker updated.

Do not rely on a host firewall to save you. Docker's [firewall page](https://docs.docker.com/engine/network/packet-filtering-firewalls/) explains that published ports bypass `ufw` rules on Linux.

## What each setting does

- `-v n8n_data:/home/node/.n8n` keeps your data outside the container. With the default SQLite database, this folder holds the database and the encryption key.
- `TZ` sets the system time zone inside the container.
- `GENERIC_TIMEZONE` sets the time zone used by schedule nodes such as the Schedule Trigger.
- `N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true` enforces secure permissions on the n8n settings file.
- `-p 127.0.0.1:5678:5678` makes the editor reachable from this computer only.

## Protect the encryption key

n8n creates a random [encryption key](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/set-a-custom-encryption-key) on first launch and uses it to encrypt stored credentials. If you lose it, those credentials cannot be decrypted and you have to create them again.

You may supply your own through `N8N_ENCRYPTION_KEY`. For production, n8n suggests generating a strong one, for example with `openssl rand -hex 32`, and storing a copy somewhere other than the server. Do not change the key on an existing database: n8n will not start with a different one. If you do set it, do so before the first start and pass the same `-e N8N_ENCRYPTION_KEY=...` every time you recreate the container, updates included.

Never paste the key into a chat, a screenshot or a Git repository. The habits in [storing API keys safely](@guide:api-key-safety) apply here too.

## Back up before you need it

n8n's [backup page](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/backup-and-restore) says a full backup includes the `.n8n` folder, plus your external database if you use PostgreSQL. It advises stopping n8n before copying the SQLite file. The command below adapts Docker's [volume backup example](https://docs.docker.com/engine/storage/volumes/) to this container:

```bash
docker stop n8n
docker run --rm --volumes-from n8n -v "$(pwd)":/backup ubuntu \
 tar cvf /backup/n8n-data-$(date +%Y%m%d-%H%M).tar /home/node/.n8n
docker start n8n
```

The date and time in the file name stop a new backup from overwriting an older one. Go on only if the command finished without errors and the file is there. The archive contains your stored credentials and, unless you supply your own through the environment, the key that unlocks them, so store it as carefully as a password file. A backup you have never restored is only a hope.

To restore, unpack the archive into a **new** volume, so the current one stays untouched. Replace `<BACKUP_FILE>` with the file name, and pick a volume name you have not used:

```bash
docker volume create n8n_data_restore
docker run --rm -v n8n_data_restore:/home/node/.n8n -v "$(pwd)":/backup ubuntu \
 tar xvf /backup/<BACKUP_FILE> -C /
```

Then stop and remove the `n8n` container, and run the full `docker run` command again with `-v n8n_data_restore:/home/node/.n8n` and the image tag of the version that made the backup, written as `n8nio/n8n:<OLD_VERSION>`. This is my adaptation of Docker's restore example. Practise it on a spare machine before you need it.

You can also export workflows and credentials as files, and run n8n's [security audit](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/run-security-audits):

```bash
docker exec -u node -it n8n n8n export:workflow --backup --output=/home/node/.n8n/backups/workflows/
docker exec -u node -it n8n n8n export:credentials --backup --output=/home/node/.n8n/backups/credentials/
docker cp n8n:/home/node/.n8n/backups ./n8n-export
docker exec -u node -it n8n n8n audit
```

These exports are not a full backup. They leave out users, execution history, variables and instance settings, including the key.

## Update without surprises

n8n's [update advice](https://docs.n8n.io/deploy/host-n8n/keep-n8n-running/update-n8n) is to update often, at least monthly, read the release notes for breaking changes, and test first where you can. Note your current version with `docker exec n8n n8n --version`, because you need it to go back. An untagged pull fetches the latest stable release, which can be a new major version. Back up, then:

```bash
docker pull n8nio/n8n
docker stop n8n
docker rm n8n
# then run the full "docker run" command above again
# (from "docker run" only, not "docker volume create")
```

Removing the container does not remove the named volume. Do not delete `n8n_data`. Note also that going back to an older image does not reverse database changes, so the pre-update backup is your way back.

## Putting it on a server

Webhooks from other services need an address they can reach. For a server, follow the official [Docker Compose setup](https://docs.n8n.io/deploy/host-n8n/install-options/use-a-cloud-provider/use-docker-compose). It adds the Traefik reverse proxy, which obtains TLS certificates and redirects HTTP to HTTPS, and it binds n8n's own port to localhost. You need a subdomain with a DNS record pointing to the server, and an `.env` file with your domain, time zone and certificate email.

Read the Compose file before you use it. When checked, it started Traefik with `--api.insecure=true` and mounted the Docker socket into Traefik. It does not publish Traefik's dashboard port, so do not add one, and consider removing that flag if you do not need it.

Complete the owner setup immediately. On a fresh instance, the first person to finish that screen becomes the owner.

Then work through the [production security checklist](https://docs.n8n.io/deploy/host-n8n/configure-n8n/security/security-checklist). Its points include:

- do not expose n8n directly to the internet, and open only the ports you need;
- require authentication on webhooks that accept outside input;
- block nodes that run commands or touch the host if you do not need them;
- disable the public API if nobody uses it.

Also read how to [verify a webhook signature](@guide:webhook).

The install page describes a tunnel option for local testing and says it is not safe for production. Do not use it as a shortcut to a public address.

## Common problems

| Symptom | First thing to check |
| --- | --- |
| Browser cannot connect | Is the container running? Look with `docker ps -a` and `docker logs n8n` |
| Name already in use | An old container called `n8n` still exists |
| Data seems gone | Did you start with a different volume name? |
| Schedule fires at the wrong hour | `GENERIC_TIMEZONE` |
| Server version unreachable | DNS record and firewall |

## Go deeper

PostgreSQL can replace SQLite, and the install page shows the variables. Keep the `.n8n` volume even then, because it still holds the key. Once your instance is stable, a good first project is [AI email automation with n8n](@guide:automate-email-with-n8n), keeping a person in the loop before anything is sent. For jobs that are only a script, [running it on a schedule](@guide:schedule-scripts) may be simpler than a server.

## FAQ

### Can I run n8n on a Windows or Mac laptop?

The install page lists Docker Desktop for both. Scheduled workflows only run while the computer and Docker are running.

### Is the local setup safe enough for real credentials?

It is less exposed than a public server, but anyone who can use your computer or read the backup archive may get at your data. Use limited-permission credentials.

### Do I need PostgreSQL?

Not to start. n8n uses SQLite by default.

### What happens if I delete the container?

With the named volume mounted, your data stays in the volume. Deleting the volume removes it.
