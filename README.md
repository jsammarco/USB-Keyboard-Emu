# USB Keyboard Emulator

This project turns a microcontroller like the Raspberry Pi Pico running CircuitPython into a **USB keyboard emulator**. When plugged into a host computer, it types a PowerShell command to speak a phrase using the built-in Windows Text-to-Speech (TTS) engine and then opens a website — all **automatically and silently**.

---

## Features

- Emulates a USB keyboard via `adafruit_hid`
- Launches the Windows Run dialog (`Win+R`)
- Runs a **PowerShell command in hidden mode** that uses TTS to speak a message
- Opens a web browser to `https://ConsultingJoe.com`
- Uses a custom `write_fast()` function for faster text output

---

## Demo Behavior

1. Waits 2 seconds for USB to be recognized by the host
2. Opens `Win+R` and runs this PowerShell command (hidden):

   ```powershell
   powershell -WindowStyle Hidden -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('Thank you for visiting Consulting Joe dot com!')"
   ```

3. After speaking, it opens the default web browser to:

   ```
   https://ConsultingJoe.com
   ```

---

## CircuitPython Setup

1. Flash your board with CircuitPython (e.g. Raspberry Pi Pico)
2. Copy the following files to the `CIRCUITPY` drive:
   - `code.py` (your main script)
   - `lib/adafruit_hid` (download from [Adafruit HID Library](https://github.com/adafruit/Adafruit_CircuitPython_HID))

---

## Requirements

- CircuitPython-compatible microcontroller (Raspberry Pi Pico, etc.)
- CircuitPython 7.0 or later
- `adafruit_hid` library installed in `/lib`

---

## Customization

- Change the spoken phrase by editing the `.Speak('...')` text
- Change the URL to open your own landing page or app
- Add delays or key combos for advanced payloads

---

## Legal Notice

This tool is for educational and demonstration purposes only. Do **not** use it without permission on computers you do not own or have authorization to access.

---

## Author

[Consulting Joe](https://consultingjoe.com)
