# Project 1 – HTTPS from Scratch

A minimal **HTTP** and **HTTPS** server built using only the **Python standard library** (`http.server`, `ssl`, `json`). This project demonstrates how **TLS** secures plain HTTP traffic, how to generate self-signed certificates with OpenSSL, and how to compare unencrypted vs. encrypted communication in Wireshark.

## What It Shows

- Generating a self-signed TLS certificate (`cert.pem`) and private key (`key.pem`) using **OpenSSL**
- Wrapping a plain TCP server socket with TLS (`ssl.SSLContext`, **TLS 1.2 minimum**)
- Serving a simple JSON API (`/` and `/status`) that simulates a connected device
- Basic request logging (timestamp, client IP, HTTP method, and path) as a first step toward auditability
- Comparing plaintext **HTTP** traffic against encrypted **HTTPS** traffic in **Wireshark**

## Project Structure

```text
https_Communication_project/
├── http_server.py    # Plain HTTP server (localhost:8443)
├── https_server.py   # HTTPS server with TLS 1.2+ socket wrapping (localhost:8443)
└── README.md
```

## API Endpoints

Both servers listen on `localhost:8443` and expose the following JSON endpoints:

| Method | Endpoint | Status | Response |
| :--- | :--- | :---: | :--- |
| `GET` | `/` | `200` | `{"message": "Hello over HTTP!"}` (HTTP) / `{"message": "Hello over HTTPS!"}` (HTTPS) |
| `GET` | `/status` | `200` | `{"device": "demo-device-01", "status": "online"}` |
| `GET` | `*` | `404` | `{"error": "not found"}` |

## Prerequisites

- **Python 3** (no external packages required)
- **OpenSSL** (for generating the self-signed certificate)
- **curl** (for testing requests and inspecting the TLS handshake)
- **Wireshark** (optional, for packet capture analysis)

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Maheen-Sabir/https_Communication_project.git
cd https_Communication_project
```

### 2. Generate a Self-Signed Certificate

Create a certificate valid for `localhost` (with Subject Alternative Name):

```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem \
  -days 365 -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost"
```

> **Security Note:** Never commit `key.pem` (your private key) to GitHub. Add `key.pem` or `*.pem` to your `.gitignore` file.

### 3. Run & Test the HTTPS Server

Start the HTTPS server:

```bash
python https_server.py
```

In a second terminal, test the endpoints using the generated certificate:

```bash
# Check the device status endpoint
curl --cacert cert.pem https://localhost:8443/status

# View the full TLS handshake with verbose output (-v)
curl -v --cacert cert.pem https://localhost:8443/
```

### 4. Run & Test the Plain HTTP Server (for Comparison)

Both servers use port `8443`. Stop the HTTPS server first (`Ctrl + C`), then run:

```bash
python http_server.py
```

In a second terminal:

```bash
curl http://localhost:8443/
curl http://localhost:8443/status
```

## How HTTPS Works Here

In `https_server.py`, the standard TCP socket is wrapped with a TLS context before serving requests:

```python
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.minimum_version = ssl.TLSVersion.TLSv1_2
context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
server.socket = context.wrap_socket(server.socket, server_side=True)
```

## Screenshots & Observations

### Server & Test Output

<img width="1920" height="1080" alt="HTTPS experiment screenshot 1" src="https://github.com/user-attachments/assets/9b4e957b-308f-4f86-bcf3-ed96a827997a" />
<img width="1920" height="1080" alt="HTTPS experiment screenshot 2" src="https://github.com/user-attachments/assets/43a72f8e-6544-42d9-93a9-3adb63354c88" />

### HTTP vs. HTTPS Traffic Comparison

**HTTP Communication (Plaintext):**

<img width="763" height="406" alt="HTTP plaintext communication capture" src="https://github.com/user-attachments/assets/afbde1eb-7771-4f72-a2e0-52f44adb442a" />

**HTTPS Communication (Encrypted):**

<img width="762" height="413" alt="HTTPS encrypted communication capture" src="https://github.com/user-attachments/assets/293ebc3b-acee-4f1a-a4e7-17b9198e7af2" />

### Wireshark Experiment Notes

- **TLS version and cipher suite negotiated:** _Add observed version & cipher suite (e.g., TLSv1.3 / TLS_AES_256_GCM_SHA384)_
- **Messages seen in the TLS handshake:** _Add observed messages (e.g., Client Hello, Server Hello, Certificate, Finished)_
- **Difference between HTTP and HTTPS captures:** Plain HTTP exposes request headers and JSON payloads in readable text, whereas HTTPS encrypts the application data after the TLS handshake.

## Security Notes & Limitations

- Self-signed certificates are intended for **local development and learning only**. In production, use a certificate issued by a trusted Certificate Authority (CA).
- Always keep private keys (`key.pem`) out of version control.
- Both `http_server.py` and `https_server.py` bind to port `8443` for demo purposes, so run only one at a time.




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
