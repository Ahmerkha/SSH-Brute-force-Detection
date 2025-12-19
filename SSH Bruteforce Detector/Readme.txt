# 🔐 SSH Brute-Force Detection Using Log Analysis (Kali Linux)

## 📌 Overview
This project demonstrates a defensive, entry-level SOC cybersecurity use case focused on detecting SSH brute-force attacks using Linux authentication logs.

The solution analyzes failed SSH login attempts, identifies suspicious IP addresses, generates alerts, and supports mitigation using Fail2Ban.

---

## 🎯 Objectives
- Monitor SSH authentication logs
- Detect repeated failed login attempts
- Identify suspicious IP addresses
- Generate security alerts
- Implement basic mitigation

---

## 🛠 Tools & Technologies
- Kali Linux
- Python 3
- OpenSSH
- Linux Logs (`/var/log/auth.log`)
- Fail2Ban

---

## 🧠 Detection Logic
- Parse SSH authentication logs
- Extract IPv4 and IPv6 addresses
- Count failed login attempts per IP
- Flag IPs exceeding a defined threshold

---

## ▶️ How to Run

```bash
sudo python3 src/ssh_bruteforce_detector.py
