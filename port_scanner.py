import socket
import time
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
import argparse

def scan_port(target_ip, port, open_ports, common_ports, results):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)

        result = sock.connect_ex((target_ip, port))

        if result == 0:
            service = common_ports.get(port, "Unknown")

            banner = "No banner"
            if port == 80:
                sock.send(b"GET / HTTP/1.1\r\nHost: dummy\r\n\r\n")
                banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()[:200]
            else:
                try:
                    banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
                except:
                    banner = "No banner"

            print(f"[+] Port {port} ({service}) OPEN | Banner: {banner}")
            open_ports.append(port)
            results.append({'port': port, 'service': service, 'banner': banner})

        sock.close()

    except:
        pass

def main():
    print("=" * 50)
    print("Advanced Port Scanner")
    print("=" * 50)
    
    parser = argparse.ArgumentParser(description="Advanced Port Scanner with Banner Grabbing")
    parser.add_argument("-t", "--target", required=True, help="Target IP or domain")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range (e.g. 1-1000)")
    args = parser.parse_args()
    
    target = args.target
    start_port, end_port = map(int, args.ports.split("-"))
    
    target_ip = socket.gethostbyname(target)
    print(f"\nScanning target: {target} ({target_ip})")
    print(f"Ports: {start_port}-{end_port}")
    
    common_ports = {
        21: "FTP",
        22: "SSH",
        23: "TELNET",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        993: "IMAPS",
        995: "POP3S",
        8080: "HTTP-ALT"
    }
    
    open_ports = []
    results = []
    start_time = time.time()
    
    print("Scanning ports...")
    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, target_ip, port, open_ports, common_ports, results)

    end_time = time.time()
    scan_time = end_time - start_time
    
    # Save results
    with open("scan_results.txt", "w") as f:
        f.write(f"Scan of {target} ({target_ip}) - {len(open_ports)} open ports\n")
        f.write(f"Time: {scan_time:.2f}s | Ports {start_port}-{end_port}\n\n")
        for res in results:
            f.write(f"Port {res['port']} ({res['service']}) OPEN | Banner: {res['banner']}\n")
    
    print("\n" + "=" * 50)
    print("Scan completed!")
    print(f"Time taken: {scan_time:.2f} seconds")
    print(f"Open ports found: {len(open_ports)}")
    print("Results saved to scan_results.txt")
    if open_ports:
        print("Open ports:", ", ".join(map(str, open_ports)))
    print("=" * 50)

if __name__ == "__main__":
    main()

