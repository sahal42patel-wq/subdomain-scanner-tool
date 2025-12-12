# Python Subdomain Scanner 🕵️‍♂️

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python)
![Category](https://img.shields.io/badge/Category-Web_Security-red)

## 📄 Description
A lightweight Python tool designed for **Ethical Hacking** and **Reconnaissance**. It automates the process of subdomain enumeration by checking a target domain against a wordlist of common subdomains (like `admin`, `dev`, `test`). 

## 🚀 Features
- **Fast Enumeration:** Uses the `requests` library to ping multiple endpoints.
- **Error Handling:** Gracefully ignores unreachable subdomains.
- **Custom Wordlists:** Allows users to supply their own list of subdomains to check.

## 🛠️ How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/subdomain-scanner-tool.git](https://github.com/YOUR_USERNAME/subdomain-scanner-tool.git)

   Navigate to the folder:
   cd subdomain-scanner-tool

   Run the script with a target and wordlist:
   python subdomain_scanner.py google.com subdomains.txt

   Usage Example
   --- Starting Scan on: google.com ---

[+] Discovered: [http://www.google.com](http://www.google.com)
[+] Discovered: [http://mail.google.com](http://mail.google.com)
[+] Discovered: [http://blog.google.com](http://blog.google.com)

⚠️ Disclaimer
This tool is for educational purposes and ethical testing only. Do not use it on websites you do not own or have permission to test.

