# Server Daemon with TLS and Multithreading

A Python TCP server that supports TLS encryption, multiple client connections using threading, and background execution as a Linux systemd service.

## 1. Project Features

- TCP socket communication
- TLS encryption using Python's `ssl` module
- Multiple clients using Python threading
- Linux background service using systemd
- Service monitoring and logging using `journalctl`

## 2. Generate Server Keys

Generate a self-signed TLS certificate for local testing:

```bash
openssl req -x509 -newkey rsa:2048 \
-keyout server.key \
-out server.crt \
-days 365 \
-nodes \
-subj "/CN=localhost" \
-addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
```

Protect the private key:

```bash
chmod 600 server.key
```

Generated files:

- `server.key` – Private key.
- `server.crt` – Server certificate.

**Note:** These certificates are intended for local testing, not production use.

## 3. Run the Server Manually

```bash
python3 server.py
```

## 4. Configure systemd

Create a service file:

```bash
sudo nano /etc/systemd/system/my-tls-server.service
```

Add the following configuration:

```ini
[Unit]
Description=My Python TLS Server
After=network.target

[Service]
Type=simple
User=kali
WorkingDirectory=/home/kali/project/server_deamon
ExecStart=/usr/bin/python3 -u /home/kali/project/server_deamon/server.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Save the file.

Reload systemd:

```bash
sudo systemctl daemon-reload
```

Start the service:

```bash
sudo systemctl start my-tls-server
```

Enable automatic startup at boot:

```bash
sudo systemctl enable my-tls-server
```

## 5. Test the TLS Connection

Connect to the server using OpenSSL:

```bash
openssl s_client -connect 127.0.0.1:9000 -CAfile server.crt
```

This establishes a TLS connection and verifies the server certificate against the supplied certificate file.

## 6. Manage the Service

Check service status:

```bash
sudo systemctl status my-tls-server
```

Stop the service:

```bash
sudo systemctl stop my-tls-server
```

Restart the service:

```bash
sudo systemctl restart my-tls-server
```

## 7. View Server Logs

Follow logs in real time:

```bash
sudo journalctl -u my-tls-server -f
```

View recent logs:

```bash
sudo journalctl -u my-tls-server -n 50
```

---

## Technologies Used

- Python 3
- Socket Programming
- TLS / SSL
- OpenSSL
- Threading
- Linux systemd
