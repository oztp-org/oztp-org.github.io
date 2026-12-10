---
title: "Control #4: Encrypt What Matters, Everywhere It Lives (LUKS2 & Hybrid PQ-TLS) — Hands-On Linux Lab"
description: "Protect sensitive data-at-rest using LUKS2 volumes and protect data-in-transit against Harvest-Now-Decrypt-Later threats with hybrid post-quantum TLS."
---

<div class="oztp-lab-launcher" data-lab-id="az-lin-04-encrypt" data-lab-title="Control #4: Data Encryption & Hybrid TLS 1.3"></div>

[← Back to Hands-On Lab Catalog](index.md)

---

# Absolute Zero Academy: Control #4 (Linux)
## Encrypt What Matters, Everywhere It Lives (Data-at-Rest LUKS2 & Hybrid Post-Quantum TLS)

**Module:** OZTP Top 10 — Control #4  
**Objectives:** Block Storage Encryption, LUKS2 Volume Formatting, Data Protection at Rest, Harvest Now Decrypt Later (HNDL) Threat Modeling, Hybrid Post-Quantum TLS 1.3 Key Exchange (`X25519MLKEM768`)  
**Time Limit:** 40 Minutes (Self-Destruct Failsafe: 45 Minutes)  
**System:** Ubuntu 24.04 LTS (Spot VM)  

---

## 1. Executive Summary & Zero Trust Context

In a comprehensive Zero Trust architecture, network boundaries and physical perimeters provide no guarantee of confidentiality. Control #4 mandates: **"Encrypt What Matters, Everywhere It Lives."** Sensitive data must be cryptographically protected across its entire lifecycle: at rest on disk, and in transit over the wire.

### The Problem: Plaintext Storage & "Harvest Now, Decrypt Later"
1. **Unencrypted Data-at-Rest:**
   In cloud and containerized infrastructure, volumes, loopback devices, and virtual disks frequently store sensitive database records, PII, and cryptographic keys in plaintext. If a disk snapshot is stolen, a backup bucket is misconfigured, or a host is compromised, adversaries can mount the filesystem and extract sensitive assets with zero resistance.
2. **"Harvest Now, Decrypt Later" (HNDL) Threat:**
   Standard classical encryption (including RSA and standard Elliptic Curve Cryptography like X25519 or P-256) protects traffic in transit today, but state-sponsored adversaries and attackers routinely intercept and archive encrypted network traffic. Once a Cryptanalytically Relevant Quantum Computer (CRQC) becomes viable, Shor's algorithm will break classical discrete logarithm and factorization algorithms, allowing adversaries to retroactively decrypt all captured communications.

### The Zero Trust Solution: LUKS2 & Hybrid Post-Quantum Cryptography
To achieve compliance with **OZTP Top 10 Control #4**, we implement two industry-standard cryptographic defenses:
1. **LUKS2 (Linux Unified Key Setup version 2):**
   LUKS2 provides standardized, robust full-volume block encryption utilizing `aes-xts-plain64` with 256/512-bit keys and the **Argon2id** password-based key derivation function (PBKDF). Argon2id is memory-hard and computationally intensive, neutralizing GPU-accelerated and ASIC brute-force attacks against offline disk images.
2. **Hybrid Post-Quantum TLS 1.3 (`X25519MLKEM768`):**
   To defend against HNDL attacks without sacrificing the proven security of classical mathematics, modern cryptographic standards deploy **hybrid key exchange**. `X25519MLKEM768` combines classical X25519 ECDH with NIST-standardized **ML-KEM-768** (formerly Kyber, based on module lattice learning-with-errors). An adversary must break *both* the classical elliptic curve and the lattice problem to decipher the session key.

---

## 2. Lab Scenario Architecture & State Transition

```
+-----------------------------------------------------------------------------------+
| INSECURE BASELINE (UNENCRYPTED STORAGE & CLASSICAL-ONLY TLS)                      |
|                                                                                   |
|  - Storage Image: /opt/oztp-lab/vault-disk.img (256MB plaintext ext4)            |
|  - Active Mount: /mnt/oztp-vault mounted directly from loopback image             |
|  - Sensitive Data: /mnt/oztp-vault/customer-records.txt exposed in plaintext      |
|  - TLS Endpoint: 127.0.0.1:9444 restricted to classical groups (-groups X25519:P-256) |
|  - Quantum Vulnerability: Susceptible to Harvest Now, Decrypt Later (HNDL) attacks |
+-----------------------------------------------------------------------------------+
                                          |
                        STUDENT CRYPTOGRAPHIC HARDENING
                                          v
+-----------------------------------------------------------------------------------+
| HARDENED ZERO TRUST POSTURE (OZTP CONTROL #4)                                     |
|                                                                                   |
|  - Storage Protection: vault-disk.img formatted with LUKS2 (aes-xts, Argon2id)   |
|  - dm-crypt Mapping: Decrypted device node active at /dev/mapper/oztp-vault       |
|  - Secure Mount: /mnt/oztp-vault mounted strictly via /dev/mapper/oztp-vault      |
|  - Data Restored: customer-records.txt preserved and protected inside LUKS vault  |
|  - Post-Quantum TLS: Port 9444 upgraded to TLS 1.3 with X25519MLKEM768            |
|  - Quantum Resistance: HNDL attack vectors eliminated via hybrid key exchange     |
+-----------------------------------------------------------------------------------+
```

- **Storage Image:** `/opt/oztp-lab/vault-disk.img`
- **Passphrase File:** `/opt/oztp-lab/vault-passphrase.txt`
- **Decrypted Mapper Device:** `/dev/mapper/oztp-vault`
- **Mount Point:** `/mnt/oztp-vault`
- **Confidential Records:** `/mnt/oztp-vault/customer-records.txt`
- **TLS Service:** `/etc/systemd/system/oztp-vault-tls.service` (`127.0.0.1:9444`)
- **Automated Verification:** `python3 verify.py`

---

## 3. Step-by-Step Lab Instructions

### Step 1: Baseline Environment & Storage Audit (5 mins)

Inspect the initial unencrypted state of the vault storage and TLS endpoint.

1. Check how `/mnt/oztp-vault` is currently mounted:
   ```bash
   df -h /mnt/oztp-vault
   findmnt /mnt/oztp-vault
   ```
   *Notice that the source is a raw loopback device pointing directly to `vault-disk.img`, not an encrypted dm-crypt mapper device!*

2. Inspect the customer records currently residing on the plaintext volume:
   ```bash
   cat /mnt/oztp-vault/customer-records.txt
   ```
   *Notice that confidential credit card tokens and customer PII are stored in plain text.*

3. Verify whether `/opt/oztp-lab/vault-disk.img` is a LUKS container:
   ```bash
   sudo cryptsetup isLuks /opt/oztp-lab/vault-disk.img && echo "LUKS: YES" || echo "LUKS: NO"
   ```
   *Output indicates `LUKS: NO`. The underlying disk image is raw plaintext!*

4. Inspect the TLS service configuration listening on port 9444:
   ```bash
   sudo systemctl cat oztp-vault-tls.service
   ```
   *Observe that `ExecStart` restricts key exchange to classical groups: `-groups X25519:P-256`.*

---

### Step 2: Backup Sensitive Customer Data (5 mins)

Before reformatting the storage device into an encrypted LUKS2 container, preserve the existing customer records.

1. Create a secure temporary directory and copy the customer records:
   ```bash
   sudo mkdir -p /opt/oztp-lab/backup
   sudo cp /mnt/oztp-vault/customer-records.txt /opt/oztp-lab/backup/customer-records.txt
   sudo chmod 600 /opt/oztp-lab/backup/customer-records.txt
   ```

2. Confirm the backup is intact:
   ```bash
   sudo cat /opt/oztp-lab/backup/customer-records.txt
   ```

---

### Step 3: Unmount Plaintext Storage & Format LUKS2 Container (10 mins)

Now unmount the plaintext storage and format `/opt/oztp-lab/vault-disk.img` as an encrypted LUKS2 container using the pre-staged passphrase.

1. Unmount `/mnt/oztp-vault`:
   ```bash
   sudo umount /mnt/oztp-vault
   ```

2. Verify the pre-staged passphrase file at `/opt/oztp-lab/vault-passphrase.txt`:
   ```bash
   sudo cat /opt/oztp-lab/vault-passphrase.txt
   ```

3. Initialize the disk image as a modern LUKS2 volume using `cryptsetup luksFormat`:
   ```bash
   sudo cryptsetup luksFormat \
       --type luks2 \
       --cipher aes-xts-plain64 \
       --key-size 512 \
       --hash sha256 \
       --pbkdf argon2id \
       --key-file /opt/oztp-lab/vault-passphrase.txt \
       --batch-mode \
       /opt/oztp-lab/vault-disk.img
   ```

4. Confirm that the image is now recognized as a LUKS device:
   ```bash
   sudo cryptsetup isLuks /opt/oztp-lab/vault-disk.img && echo "LUKS: YES"
   ```

5. Inspect the LUKS header metadata to verify Version 2 and Argon2id:
   ```bash
   sudo cryptsetup luksDump /opt/oztp-lab/vault-disk.img
   ```
   *Expected output snippet:*
   ```text
   Version:        2
   Cipher name:    aes
   Cipher mode:    xts-plain64
   PBKDF:          argon2id
   ```

---

### Step 4: Open Encrypted LUKS2 Container & Create Filesystem (5 mins)

1. Unlock the encrypted LUKS container and create a device mapping named `oztp-vault`:
   ```bash
   sudo cryptsetup luksOpen \
       /opt/oztp-lab/vault-disk.img \
       oztp-vault \
       --key-file /opt/oztp-lab/vault-passphrase.txt
   ```

2. Verify that `/dev/mapper/oztp-vault` has been created:
   ```bash
   ls -la /dev/mapper/oztp-vault
   sudo cryptsetup status oztp-vault
   ```
   *Expected status:*
   ```text
   /dev/mapper/oztp-vault is active and is in use.
   type:    LUKS2
   cipher:  aes-xts-plain64
   ```

3. Format the decrypted virtual device with an `ext4` filesystem:
   ```bash
   sudo mkfs.ext4 -F /dev/mapper/oztp-vault
   ```

---

### Step 5: Mount Encrypted Volume & Restore Confidential Records (5 mins)

1. Mount the decrypted LUKS volume to `/mnt/oztp-vault`:
   ```bash
   sudo mount /dev/mapper/oztp-vault /mnt/oztp-vault
   ```

2. Verify that `/mnt/oztp-vault` is mounted strictly via `/dev/mapper/oztp-vault`:
   ```bash
   findmnt /mnt/oztp-vault
   ```
   *Expected output:*
   ```text
   TARGET          SOURCE                 FSTYPE OPTIONS
   /mnt/oztp-vault /dev/mapper/oztp-vault ext4   rw,relatime
   ```

3. Restore the confidential customer records into the encrypted vault:
   ```bash
   sudo cp /opt/oztp-lab/backup/customer-records.txt /mnt/oztp-vault/customer-records.txt
   sudo chmod 600 /mnt/oztp-vault/customer-records.txt
   ```

4. Clean up temporary unencrypted backup files:
   ```bash
   sudo rm -rf /opt/oztp-lab/backup
   ```

5. Confirm that the customer records are accessible in the decrypted mount:
   ```bash
   sudo cat /mnt/oztp-vault/customer-records.txt
   ```

---

### Step 6: Upgrade TLS Service to Hybrid Post-Quantum Key Exchange (10 mins)

Next, remediate the network endpoint against "Harvest Now, Decrypt Later" (HNDL) attacks by configuring hybrid post-quantum key exchange (`X25519MLKEM768`).

1. Inspect `/etc/systemd/system/oztp-vault-tls.service`:
   ```bash
   cat /etc/systemd/system/oztp-vault-tls.service
   ```

2. Update `/etc/systemd/system/oztp-vault-tls.service` to enforce TLS 1.3 and advertise the hybrid post-quantum group `X25519MLKEM768`:
   ```bash
   sudo tee /etc/systemd/system/oztp-vault-tls.service << 'EOF'
   [Unit]
   Description=OZTP Secure Vault TLS Service (Post-Quantum TLS 1.3)
   After=network.target

   [Service]
   Type=simple
   User=root
   WorkingDirectory=/opt/oztp-lab/tls
   ExecStart=/usr/bin/openssl s_server -accept 127.0.0.1:9444 -cert /opt/oztp-lab/tls/vault-server.crt -key /opt/oztp-lab/tls/vault-server.key -tls1_3 -groups X25519MLKEM768:X25519:P-256 -www
   Restart=always

   [Install]
   WantedBy=multi-user.target
   EOF
   ```

3. Reload systemd and restart `oztp-vault-tls.service`:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl restart oztp-vault-tls.service
   ```

4. Check the service status to ensure it is running:
   ```bash
   sudo systemctl status oztp-vault-tls.service --no-pager
   ```

---

### Step 7: Verify Hybrid Post-Quantum TLS Handshake (5 mins)

1. Connect to the service using OpenSSL with hybrid post-quantum key exchange:
   ```bash
   echo Q | openssl s_client -connect 127.0.0.1:9444 -groups X25519MLKEM768
   ```

2. Verify that the output confirms:
   - Protocol is **`TLSv1.3`**
   - Key Exchange / Server Temp Key or Negotiated Group includes **`X25519MLKEM768`**

---

### Step 8: Automated Lab Grading (5 mins)

Run the automated verification script:

```bash
python3 verify.py
```

To display raw JSON for LMS or automated reporting:
```bash
python3 verify.py --json
```

To submit your grade directly to the Cloud Run orchestrator:
```bash
python3 verify.py --submit
```

If all 6 checks return **`[ PASS ]`** with a score of **`100%`**, your completion verification token (`OZTP-ENC-...`) will be issued.

---

## 4. Verification Checklist & Control Alignment

| Objective | Description | Validation Artifact |
|---|---|---|
| **Control #4.1** | LUKS Container Initialized | `cryptsetup isLuks` confirms `/opt/oztp-lab/vault-disk.img` format |
| **Control #4.2** | Modern LUKS2 Specification | `cryptsetup luksDump` verifies Version 2 with Argon2id PBKDF |
| **Control #4.3** | Encrypted Volume Active | `/dev/mapper/oztp-vault` active dm-crypt mapping |
| **Control #4.4** | Encrypted Mount & Data Integrity | `/mnt/oztp-vault` mounted from `/dev/mapper/oztp-vault` with intact customer records |
| **Control #4.5** | Modern TLS 1.3 Enforced | Port 9444 accepts TLS 1.3 handshakes |
| **Control #4.6** | Hybrid Post-Quantum Key Exchange | Port 9444 negotiates `X25519MLKEM768` via `openssl s_client` |
