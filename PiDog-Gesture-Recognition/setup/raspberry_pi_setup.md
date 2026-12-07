# Stage 1 – Raspberry Pi 5 Initial Setup

This section records the preparation required before installing PiDog software. It follows the SunFounder Quick Guide on Python and Raspberry Pi's OS installation workflow.

## Hardware and materials

- Raspberry Pi 5
- Compatible microSD card (16 GB or larger; back up anything on it first)
- Computer with microSD card reader
- Raspberry Pi power supply
- Network connection
- Monitor/keyboard/mouse for local setup, or Wi-Fi for headless setup
- PiDog V2 and its compatible Robot HAT

**Compatibility:** SunFounder identifies PiDog V2 as the version compatible with Raspberry Pi 5. Confirm the hardware is V2 before assembly/use.

## Install Raspberry Pi OS

1. Install Raspberry Pi Imager on the Windows computer.
2. Insert the microSD card into the computer.
3. In Imager, choose Raspberry Pi 5 as the device.
4. Select the recommended Raspberry Pi OS **64-bit** image.
5. Select the correct microSD card as storage.
6. Configure hostname, username, password, Wi-Fi, locale, and SSH if setting up headlessly.
7. Write and verify the image. This erases the selected microSD card.
8. Insert the card into the Raspberry Pi 5 and power it on.

## Connect to the Raspberry Pi

For a headless connection, enable SSH in Raspberry Pi Imager and connect from Windows PowerShell:

```powershell
ssh username@hostname.local
```

Replace `username` and `hostname` with the values configured in Imager. Accept the host key prompt only when connecting to your own Pi, then enter the password.

## Update the operating system

After connecting:

```bash
sudo apt update
sudo apt full-upgrade -y
sudo reboot
```

Reconnect after the Raspberry Pi restarts.

## Verify the platform

```bash
cat /etc/os-release
uname -m
python3 --version
```

Keep a note of the OS release, architecture, and Python version for reproducibility.

## Project-specific history

The development notes show the user prepared Raspberry Pi OS on a microSD card and later accessed the Pi remotely from Windows PowerShell over SSH. The project environment used the Raspberry Pi account `user16` and host `grp16`. Credentials are intentionally not documented.
