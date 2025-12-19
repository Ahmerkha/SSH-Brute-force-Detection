# SSH Brute-Force Detection Using Log Analysis

## Objective
The objective of this project is to detect suspicious SSH brute-force login attempts by analyzing Linux authentication logs.

## Tools Used
- Kali Linux
- Python
- OpenSSH
- Linux Authentication Logs
- Fail2Ban (Mitigation)

## Detection Logic
SSH failed login attempts were identified using keyword-based log analysis. 
IPs exceeding a predefined threshold of failed attempts were flagged as suspicious.

## Logs Analyzed
- /var/log/auth.log

## Results
Multiple failed SSH attempts from the same IP address were successfully detected and reported.

## Mitigation
Fail2Ban was implemented to automatically block malicious IP addresses attempting brute-force attacks.

## Conclusion
This project demonstrates SOC Tier-1 capabilities including log analysis, threat detection, alerting, and mitigation.
