*This project has been created as part of the 42 curriculum by werlim.*

# Born2beRoot

## Description

Born2beRoot is an introduction to virtualization and system administration. The goal is to install a minimal, headless Linux server inside a virtual machine and secure it according to strict rules: encrypted LVM partitions, an SSH service on a non-standard port, a firewall, a strong password policy, a hardened `sudo` configuration, and a monitoring script that broadcasts system information every 10 minutes.

This server runs **Debian 13 (trixie), arm64**, in **VirtualBox** on an Apple Silicon Mac. No graphical interface is installed.

The bonus part adds a detailed partition layout, a WordPress site served by lighttpd, MariaDB and PHP, and **fail2ban** as an extra service.

## Instructions

### Requirements

- VirtualBox (Apple Silicon build) on macOS
- The VM disk whose SHA-1 matches `signature.txt`

### Check the signature

```sh
cd ~/VirtualBox\ VMs/<vm-name>/
shasum <vm-name>.vdi
```

The output must match `signature.txt`. Booting the VM changes the disk, so evaluations run from a snapshot or a clone.

### Start and connect

1. Start the VM in VirtualBox and enter the disk encryption passphrase.
2. Log in on the console, or connect over SSH from the host:

```sh
ssh werlim@127.0.0.1 -p 4241
```

VirtualBox forwards host port 4241 to the VM's SSH port 4242.

### Bonus

- WordPress: open `http://127.0.0.1:8080` on the host (forwarded to port 80 in the VM).
- fail2ban: `sudo fail2ban-client status sshd`

## Resources

### References

- Born2beRoot subject, version 5.2
- Debian Administrator's Handbook: https://www.debian.org/doc/manuals/debian-handbook/
- Debian 13 release notes: https://www.debian.org/releases/trixie/releasenotes
- Man pages: `sshd_config(5)`, `ufw(8)`, `sudoers(5)`, `login.defs(5)`, `pam_pwquality(8)`, `chage(1)`, `crontab(5)`, `wall(1)`, `lsblk(8)`, `jail.conf(5)` (fail2ban)
- Community guides, used for orientation and cross-checked against the subject:
  - chlimous, *Born2beroot 42 Guide* (GitHub)
  - gemartin99, *Born2beroot* (GitBook): https://noreply.gitbook.io/born2beroot
- Debian bug #1087644, *openssh-server: no tty associated with login session*: https://bugs.debian.org/1087644

### How AI was used

I used AI as a tutor during this project:

- **Explanations:** concepts such as LVM, LUKS, UEFI vs BIOS, PAM, cron scheduling, how `wall` finds terminals, and what each configuration option does.
- **Verification:** building a checklist of commands to confirm each requirement.
- **Documentation:** drafting this README, which I reviewed and edited.

I wrote `monitoring.sh` myself, building it one command at a time and testing each part in the VM. Every configuration was applied and checked by me on the VM.

## Project description

### Choice of operating system

I chose **Debian**. The subject recommends it for beginners, it has extensive documentation, and its stable releases change slowly, which suits a server.

| | Debian | Rocky Linux |
|---|---|---|
| Origin | Community project, since 1993 | Community rebuild of Red Hat Enterprise Linux (successor to CentOS) |
| Package manager | `apt` / `.deb` | `dnf` / `.rpm` |
| Release model | Stable release about every 2 years, long support | Follows RHEL's release cycle, about 10 years of support |
| Security module | AppArmor (default) | SELinux (default) |
| Firewall tool | Any; UFW is simple to add | firewalld (default) |
| Strengths | Simple, very large package repository, beginner-friendly | Enterprise compatibility with RHEL, long life cycle |
| Weaknesses | Less common in RHEL-based companies | Steeper learning curve (SELinux, firewalld); KDump and SELinux setup add complexity |

### Design choices

#### Virtual machine

- VirtualBox for Apple Silicon running an **arm64** Debian image, because Apple Silicon can only run arm64 guests at normal speed.
- 4 GB RAM, 2 vCPUs, 30 GB dynamically allocated VDI disk (it only grows as data is written).

#### Partitioning

The VM boots through **UEFI**, so the disk uses a GPT partition table with an EFI System Partition. `/boot` stays unencrypted so GRUB can load the kernel before the passphrase is entered. Everything else is inside one **LUKS**-encrypted partition, which holds an **LVM** volume group named `LVMGroup`.

Sizes were entered in GB in the installer; `lsblk` shows them in GiB (1 GiB = 1024³ bytes), so 8 GB appears as 7.4G.

| Volume | Size (installer) | `lsblk` | Mount point | Reason |
|---|---|---|---|---|
| EFI System Partition | 512 MB | 487M | `/boot/efi` | Read by the UEFI firmware to find GRUB |
| boot | 512 MB | 488M | `/boot` | Kernel and initramfs, unencrypted |
| root | 8 GB | 7.4G | `/` | System and packages, with room for upgrades |
| swap | 2 GB | 1.9G | swap | Safety margin for memory spikes |
| home | 3 GB | 2.8G | `/home` | Few users with few files |
| var | 4 GB | 3.7G | `/var` | WordPress files and the MariaDB database |
| srv | 2 GB | 1.9G | `/srv` | Data served by services |
| tmp | 2 GB | 1.9G | `/tmp` | Temporary files, isolated from `/` |
| var-log | 3 GB | 2.8G | `/var/log` | Logs (including sudo I/O logs) cannot fill the root filesystem |
| *unallocated* | — | ~6.6G | — | Kept free in the volume group, so any volume can be extended later with LVM |

#### Security policies

**SSH**
- Port 4242, `PermitRootLogin no`. Only normal users can log in, then escalate with `sudo`.

**Firewall (UFW)**
- Default policy: deny incoming, allow outgoing.
- Open ports: 4242 (SSH) and, for the bonus, 80 (HTTP).

**Password policy**
- `/etc/login.defs`: `PASS_MAX_DAYS 30`, `PASS_MIN_DAYS 2`, `PASS_WARN_AGE 7`, applied with `chage` to the existing user and root.
- `pam_pwquality` in `/etc/pam.d/common-password`:
  `minlen=10 ucredit=-1 lcredit=-1 dcredit=-1 maxrepeat=3 reject_username difok=7 enforce_for_root`
- `difok` cannot apply to root, because root is not asked for the old password.

**sudo** (`/etc/sudoers.d/b2br`, edited with `visudo`)
- `passwd_tries=3` and a custom `badpass_message`.
- `log_input`, `log_output`, `logfile` and `iolog_dir` under `/var/log/sudo/`.
- `requiretty` and a restricted `secure_path`.

**AppArmor** is enabled and running at boot (Debian default).

#### User management

- User `werlim` belongs to the `sudo` and `user42` groups.
- All passwords, including root's, were changed after the policy was configured, so they comply with it.
- Hostname: `werlim42`.

#### Services

**monitoring.sh**
- Stored in `/usr/local/bin/`, owned by root.
- Run by root's crontab at boot (`@reboot`) and every 10 minutes (`*/10 * * * *`), with its output piped to `wall`.
- It reports the architecture, physical CPUs, vCPUs, RAM, disk, CPU load, last boot, LVM status, TCP connections, logged-in users, IPv4/MAC address and the number of sudo commands.

**Note on Debian 13 and `wall`:** Debian 13 removed utmp, so `wall` gets its list of terminals from systemd-logind. logind registers SSH sessions without a TTY (Debian bug #1087644), so `wall` skips them. The broadcast appears on the VM console but not in SSH sessions. `loginctl list-sessions` shows this: SSH sessions have TTY `-`.

**Bonus services**

- **WordPress** on lighttpd + PHP (FastCGI) + MariaDB. MariaDB was hardened with `mysql_secure_installation`. WordPress has its own database user with a password, limited to its own database.
- **fail2ban** (extra service): watches failed SSH logins and bans an IP after 3 failures within 10 minutes. It protects the only service exposed to the network and needs no extra open port. It is configured in `jail.local` with `port = 4242` and `backend = systemd`, because Debian 13 logs to the systemd journal.

### Comparisons

#### AppArmor vs SELinux

| | AppArmor | SELinux |
|---|---|---|
| Model | Mandatory access control based on **file paths** | Mandatory access control based on **labels** attached to every file and process |
| Configuration | Per-program profiles; readable, easier to write | Policies and contexts; powerful but complex |
| Default on | Debian, Ubuntu, SUSE | RHEL, Rocky, Fedora |
| Trade-off | Simpler, but weaker if a file is reached through another path | Finer-grained and stronger, but harder to learn and debug |

#### UFW vs firewalld

| | UFW | firewalld |
|---|---|---|
| Purpose | Simple front-end to the kernel firewall | Dynamic firewall manager |
| Concepts | Allow or deny rules by port or service | Zones (trust levels) applied to network interfaces |
| Changes | Simple commands (`ufw allow 4242`) | Runtime and permanent configurations, changed without restarting |
| Default on | Ubuntu (installable on Debian) | RHEL, Rocky, Fedora |
| Trade-off | Easy to learn, ideal for a single server | More flexible for complex, multi-interface networks |

#### VirtualBox vs UTM

| | VirtualBox | UTM |
|---|---|---|
| Developer | Oracle, open source (GPLv2) | Open source, macOS and iOS only |
| Platforms | Windows, Linux, macOS (Intel and Apple Silicon builds) | macOS (Apple Silicon and Intel) |
| Engine | Its own hypervisor | QEMU, or Apple's Virtualization framework |
| Disk format | `.vdi` | `.qcow2` |
| Strengths | Same tool across platforms; the subject's default choice | Native on Apple Silicon; can also emulate other architectures |
| Weaknesses | The Apple Silicon build is newer and runs arm64 guests only | Mac-only; emulating other architectures is slow |

I used VirtualBox, as the subject requires when it is available. Its Apple Silicon build runs the arm64 Debian image natively.