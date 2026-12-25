# Project 1 – HTTPS from scratch

A minimal HTTPS server written with the Python standard library, used to study how TLS protects HTTP traffic.

## What it shows
- Creating a self-signed TLS certificate with OpenSSL
- Wrapping a TCP server socket with TLS (`ssl.SSLContext`, TLS 1.2 minimum)
- A small JSON API (`/` and `/status`) that simulates a device
- Basic request logging (timestamp, client IP, path) as a first step towards auditability
- Comparing plain HTTP and HTTPS traffic in Wireshark

## Run
```bash
# 1. Create a self-signed certificate (valid for "localhost")
openssl req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem \
  -days 365 -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost"

# 2. Start the server
python https_server.py

# 3. In another terminal
curl --cacert cert.pem https://localhost:8443/status
curl -v --cacert cert.pem https://localhost:8443/      # -v shows the TLS handshake
```

Never commit `key.pem` to GitHub (add it to `.gitignore`).

## Observations
<!-- Fill this in after the Wireshark experiment -->
- TLS version and cipher suite negotiated:
- Messages seen in the TLS handshake:
- Difference between the HTTP and HTTPS captures:
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/9b4e957b-308f-4f86-bcf3-ed96a827997a" />
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/43a72f8e-6544-42d9-93a9-3adb63354c88" />

HTTP V/S HTTPS:
http communication:
<img width="763" height="406" alt="image" src="https://github.com/user-attachments/assets/afbde1eb-7771-4f72-a2e0-52f44adb442a" />
https communication:
<img width="762" height="413" alt="image" src="https://github.com/user-attachments/assets/293ebc3b-acee-4f1a-a4e7-17b9198e7af2" />
