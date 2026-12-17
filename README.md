# Simple Port Scanner

A Python-based port scanner that checks which ports are open on a system. Built this as part of my Cybersecurity capstone project to show how a basic network security tool works, without needing Nmap, Kali Linux, or any paid software.

**Disclaimer:** Only use this on your own system or something you have permission to scan. Scanning random systems without permission isn't okay.

## What it does

- Scans any target you give it (your own machine by default)
- You choose the port range to scan
- Uses multithreading so it doesn't take forever
- Tells you the likely service running on common ports (like HTTP, SSH, SMB, etc.)
- Gives you a clean summary at the end — total open ports and how long the scan took

## What you need

Just **Python 3** installed. That's it, no extra libraries. If you're not sure, check by typing this in your terminal:

```
python --version
```

If that doesn't work, try `python3 --version` instead.

## How to use it

**1. Download the project**

Either clone it:
```
git clone https://github.com/riyakarambalkar/Port-scanner.git
```

Or just hit **Code → Download ZIP** on the repo page and extract the folder.

**2. Run the script**

Open the folder in a terminal (or in VS Code's terminal) and run:
```
python port_scanner.py
```

**3. Enter the details when asked**

It'll ask you for a target and a port range, something like:
```
Target (hostname or IP): 127.0.0.1
Start port (default 1): 1
End port (default 1024): 1024
```

Use `127.0.0.1` if you want to scan your own machine.

**4. See your results**

It'll show you open ports live as it finds them, and give you a short summary report once it's done.

## Why this is useful

Most people have no idea which ports are open on their own system, which can be a silent security risk. This tool gives a quick, free way to check that without needing any technical background or special software.

## Possible improvements later

- UDP scanning (currently only checks TCP)
- A simple web interface instead of the terminal
- Checking open ports against known vulnerabilities

---
Made for my Cybersecurity Capstone Project.
