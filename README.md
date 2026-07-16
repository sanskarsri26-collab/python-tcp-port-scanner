🔍 Python TCP Port Scanner

A beginner-friendly Cybersecurity project built using Python.

📌 About the Project

This project is a TCP Port Scanner developed using Python's built-in socket module.

The scanner checks common TCP ports of a target host and displays whether each port is OPEN or CLOSED. It also generates a report automatically after the scan.

---

🚀 Features

- Scan common TCP ports
- Hostname to IP resolution
- Detect OPEN/CLOSED ports
- Display service names
- Count total open ports
- Measure scan time
- Automatically generate report.txt
- Exception handling for invalid hosts

---

🛠️ Technologies Used

- Python 3
- Socket Module
- File Handling
- Time Module

---

📂 Project Structure

```
Port-Scanner/
│
├── main.py
├── README.md
└── report.txt
```

---

▶️ How to Run

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Port-Scanner.git
```

Move into the project

```bash
cd Port-Scanner
```

Run

```bash
python main.py
```

---

📸 Sample Output

```
==================================================
        PYTHON PORT SCANNER
==================================================

Enter Target IP Address:
scanme.nmap.org

Scanning...

Port 22    (SSH)    : OPEN
Port 80    (HTTP)   : OPEN

Total Open Ports : 2

Scan Completed!
```

---

📖 What I Learned

- Python Socket Programming
- TCP/IP Basics
- Port Scanning
- Hostname Resolution
- Exception Handling
- File Handling
- Network Programming Basics

---

📌 Future Improvements

- Custom Port Range
- Multi-threaded Scanning
- Banner Grabbing
- Colorful Terminal Output
- Export to CSV
- GUI Version

---

👨‍💻 Author

**Sanskar Kumar Srivastava**

Cybersecurity Enthusiast | Python Learner | B.Sc. Mathematical Sciences Student