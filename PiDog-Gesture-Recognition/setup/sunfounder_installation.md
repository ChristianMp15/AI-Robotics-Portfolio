# Stage 2 – Install the SunFounder PiDog Software

Use the current official SunFounder PiDog documentation for assembly, wiring, module installation, calibration, and first demos. The commands below reflect SunFounder's published installation workflow; review the linked page for current OS-specific notes before running them.

Official guide: https://docs.sunfounder.com/projects/pidog/en/latest/python/python_start/quick_guide_on_python.html

## 1. Confirm PiDog V2

SunFounder states that PiDog V2 supports Raspberry Pi 5; the original/standard version is not compatible with Raspberry Pi 5. Verify the V2 Robot HAT and servo configuration.

## 2. Install system packages

```bash
sudo apt install git python3-pip python3-setuptools python3-smbus
```

## 3. Install Robot HAT

```bash
cd ~
git clone -b 2.5.x https://github.com/sunfounder/robot-hat.git --depth 1
cd ~/robot-hat
sudo python3 install.py
```

## 4. Install Vilib

```bash
cd ~
git clone https://github.com/sunfounder/vilib.git
cd ~/vilib
sudo python3 install.py
```

## 5. Install PiDog

```bash
cd ~
git clone https://github.com/sunfounder/pidog.git --depth 1
cd ~/pidog
sudo pip3 install . --break-system-packages
```

The package installation command can differ depending on Raspberry Pi OS/Python packaging. Follow the current SunFounder page if its instructions differ.

## 6. Install I2S audio support if required

```bash
cd ~/robot-hat
sudo bash i2samp.sh
```

Follow the script prompts and reboot if requested. This step is relevant to audio output; it is not required for the core camera/gesture classifier.

## 7. First PiDog demo

SunFounder documents the wake-up demo as:

```bash
cd ~/pidog/examples
sudo python3 1_wake_up.py
```

The first demo is intended to confirm that the PiDog software and hardware can perform basic actions. Run examples in a safe area and follow the documentation for power and servo calibration.

## 8. Servo calibration

SunFounder emphasizes calibration to avoid unstable motion or servo damage. PiDog V2 Robot HAT has a servo-zeroing button; follow the V2 calibration instructions and assembly guide. Do not assume that successful software installation means the servos are calibrated.

## Development notes

The recorded session showed initialization messages for Robot HAT, IMU, RGB strip, dual-touch sensor, sound-direction sensor, sound effects, and ultrasonic components. This is evidence that the library initialized those components during that run; it is not a substitute for individually testing each sensor or actuator.
