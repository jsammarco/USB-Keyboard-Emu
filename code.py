import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
import storage
import board, digitalio

# If not pressed, the key will be at +V (due to the pull-up).
# https://learn.adafruit.com/customizing-usb-devices-in-circuitpython/circuitpy-midi-serial#circuitpy-mass-storage-device-3096583-4
button = digitalio.DigitalInOut(board.GP2)
button.direction = digitalio.Direction.INPUT
button.pull = digitalio.Pull.UP

# Disable devices only if button is not pressed.
if button.value:
    print(f"boot: button not pressed, disabling drive")
    storage.disable_usb_drive()

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

def write_fast(layout, text):
    for char in text:
        keycode = layout.keycodes(char)
        if keycode is not None:
            layout.keyboard.press(*keycode)
            layout.keyboard.release_all()

time.sleep(2)  # Let USB initialize

# First: Launch hidden TTS command via PowerShell
kbd.send(Keycode.GUI, Keycode.R)  # Win+R
time.sleep(0.25)

tts_command = (
    'powershell -WindowStyle Hidden -Command '
    '"Add-Type -AssemblyName System.Speech; '
    '(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'Thank you for visiting Consulting Joe dot com!\')"'
)
write_fast(layout, tts_command)
kbd.send(Keycode.ENTER)
time.sleep(1)

# Second: Open a website
kbd.send(Keycode.GUI, Keycode.R)
time.sleep(0.25)
write_fast(layout, "https://ConsultingJoe.com")
kbd.send(Keycode.ENTER)