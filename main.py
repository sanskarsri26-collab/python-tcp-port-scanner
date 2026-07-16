import time
import socket

print("=" * 50)
print("        PYTHON PORT SCANNER")
print("=" * 50)

target = input("\nEnter Target IP Address: ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid IP Address or Hostname")
    exit()

print(f"\nScanning {target_ip}...\n")
start_time = time.time()
report = open("report.txt", "w")
report.write("=" * 50 + "\n")
report.write("PORT SCANNER REPORT\n")
report.write("=" * 50 + "\n\n")

report.write(f"Target IP : {target_ip}\n\n")

services = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS"
}
open_ports = 0
for port, service in services.items():

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    sock.settimeout(1)

    result = sock.connect_ex((target_ip, port))

if result == 0:
    open_ports += 1
    print(f"Port {port:<5} ({service:<7}) : OPEN")
    report.write(f"Port {port:<5} ({service:<7}) : OPEN\n")
else:
    print(f"Port {port:<5} ({service:<7}) : CLOSED")
    report.write(f"Port {port:<5} ({service:<7}) : CLOSED\n")

sock.close()
end_time = time.time()
report.write("\n")
report.write("=" * 50 + "\n")
report.write(f"Total Open Ports : {open_ports}\n")
report.write(f"Time Taken : {round(end_time-start_time,2)} Seconds\n")
report.write("=" * 50 + "\n")

print("\n" + "=" * 50)
print(f"Total Open Ports : {open_ports}")
print(f"Time Taken       : {round(end_time - start_time, 2)} seconds")
print("=" * 50)
print("\nScan Completed!")
report.close()