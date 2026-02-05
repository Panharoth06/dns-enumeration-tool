# DNS Enumeration Tool

A command-line utility for performing DNS enumeration and reconnaissance on target domains.

## Features

- DNS record lookup (A, AAAA, MX, NS, TXT, CNAME)
- Subdomain enumeration
- Reverse DNS lookups
- Batch domain processing
- Export results to JSON/CSV

## Installation

```bash
git clone https://github.com/Panharoth06/dns-enumeration-tool.git
cd dns-enumeration-tool
pip install -r requirements.txt
```

## Usage

```bash
python dns_enum.py -d example.com
python dns_enum.py -d example.com -t A,MX,NS
python dns_enum.py -d example.com -o results.json
```

## Requirements

- Python 3.8+
- dnspython
- requests