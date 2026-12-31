# PORT 0401 

**A simple TCP Port Checker built with Python.**

 PORT 0401 is a beginner cybersecurity project designed to explore networking fundamentals, TCP connections, and Python programming.

---

## About

PORT 0401 is a command-line tool that attempts to establish a TCP connection to a specified IPv4 address and port.

It helps introduce basic network reconnaissance concepts while providing hands-on experience with Python's `socket` module.

## Features

- IPv4 address validation.
- TCP port number validation.
- TCP connection testing.
- Open connection detection.
- Terminal interface with a red Teto-inspired aesthetic.

## Technologies

- **Python 3**
- `socket` — TCP networking.
- `ipaddress` — IPv4 validation.

No external Python packages required.

## Project Structure

```text
PORT0401/
│
├── main.py
├── menu.py
├── portcheck.py
└── README.md
```

| File | Purpose |
|---|---|
| `main.py` | Application entry point and coordination |
| `menu.py` | Terminal interface and display |
| `portcheck.py` | Input validation and networking logic |

## Installation

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal in the project directory.
4. Run:

```bash
python main.py
```

## Usage

Enter an IPv4 address and a TCP port number when prompted.

Example:

```text
Enter target IPv4: 127.0.0.1
Enter target port: 135
```

The application attempts to establish a TCP connection and displays the result.

### Result interpretation

| Result | Meaning |
|---|---|
| OPEN | TCP connection successfully established |
| CONNECTION FAILED | TCP connection unsuccessful |

A failed connection does not necessarily mean a port is closed. Firewalls, network restrictions, and unreachable hosts can also cause connection failures.

## Limitations

- TCP only (no UDP support).
- Checks one port at a time.
- No port-range scanning.
- No detailed error-code interpretation yet.
- No graphical interface.

## Disclaimer

This project is intended for educational purposes.

Only test devices and networks you own or have explicit permission to assess.

## Project Status

**In Development**

PORT 0401 is an ongoing personal learning project. Additional networking capabilities and improvements may be added as development progresses.

---
