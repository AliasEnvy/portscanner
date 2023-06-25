# Port Scanner

Lightweight network port scanner built to understand how scanning tools work.

## Overview

This tool scans common ports on a target host and identifies which services are running. Built while studying for Cisco networking certification.

## Features

- Multi-threaded scanning for speed
- Common port detection (FTP, SSH, HTTP, HTTPS, MySQL, etc.)
- Clean output format
- Configurable timeout

## Usage

```bash
python portscanner.py <target_ip>
```

**Example:**
```bash
python portscanner.py 192.168.1.1
```

## Requirements

- Python 3.6+
- No external dependencies

## How it Works

The scanner uses Python's socket library to attempt TCP connections on common ports. Threading is used to scan multiple ports simultaneously, significantly improving scan speed.

## Ports Scanned

FTP (20,21), SSH (22), Telnet (23), SMTP (25), DNS (53), HTTP (80), POP3 (110), NetBIOS (135,139), IMAP (143), HTTPS (443), SMB (445), MySQL (3306), RDP (3389), PostgreSQL (5432), HTTP-Alt (8080,8443)

## Educational Purpose

This project was created for learning purposes. Always ensure you have permission before scanning any network or system.

## License

MIT License - feel free to use and modify

## Example Output

```
==================================================
Scanning Target: 192.168.1.1
==================================================

Open Ports Found:

  Port    22  ->  SSH
  Port    80  ->  HTTP
  Port   443  ->  HTTPS

Total: 3 open ports
```

## Future Improvements

- Custom port range support
- Output to file
- Service version detection
- Multiple target support
