# Advanced Port Scanner (Python)

A multi-threaded TCP port scanner built in Python with banner grabbing and service detection. Designed for network reconnaissance and basic vulnerability assessment.


##  Features

*  Scan open ports on a target (IP/domain)
*  Multi-threaded scanning using ThreadPoolExecutor
*  Service detection (HTTP, SSH, etc.)
*  Banner grabbing (detect versions & server info)
*  Save scan results to file
*  Command-line interface (CLI support)


##  Technologies Used

* Python 3
* socket
* threading / concurrent.futures
* argparse


##  Usage

```bash
python port_scanner.py -t scanme.nmap.org -p 1-100



##  Example Output
[+] Port 22 (SSH) OPEN | Banner: OpenSSH
[+] Port 80 (HTTP) OPEN | Banner: Apache Server



##  Disclaimer

This tool is developed for educational purposes only. Do not scan unauthorized systems.


##  Author

Nitin Verma
