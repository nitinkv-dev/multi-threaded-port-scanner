# Port Scanner

## Description
A simple TCP port scanner built with Python sockets. Scans custom port ranges and identifies common services.

## Features
- Custom target (IP/domain)
- Custom port range
- Common port service names
- Scan timing
- Safe default target (scanme.nmap.org)

## Usage
```bash
cd port_scanner
python port_scanner.py -t scanme.nmap.org -p 1-100
```

### Examples
```
python port_scanner.py -t localhost -p 1-1000
python port_scanner.py -t scanme.nmap.org -p 80,22
```

**Output:** [+] formatted ports/banners, saved to `scan_results.txt`.

Results include full banners for recon.

## Safe Testing Targets
- `localhost` or `127.0.0.1`
- `scanme.nmap.org`

⚠️ Do not scan unauthorized systems.

## Next Level Ideas
- Multi-threaded for speed
- GUI interface
- Results export to file
