import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

def write_fast(layout, text):
    for char in text:
        keycode = layout.keycodes(char)
        if keycode is not None:
            layout.keyboard.press(*keycode)
            layout.keyboard.release_all()

time.sleep(2)  # Let USB initialize

# Step 1: Open CMD
kbd.send(Keycode.GUI, Keycode.R)  # Win+R
time.sleep(0.5)
write_fast(layout, "cmd")
kbd.send(Keycode.ENTER)
time.sleep(1.5)  # Let CMD open

# Step 2–4: Run the batch commands
# Use \r\n to simulate pressing ENTER after each command
commands = [
    r"""for /f %i in ('"wmic logicaldisk get name, volumename | find "WIN 11"" ') do (set Driveletter=%i)""",
    r'%Driveletter%',
    r'cd Win11_24H2_English_x64\sources',
    r'setupprep.exe /product server'
]

for cmd in commands:
    write_fast(layout, cmd)
    kbd.send(Keycode.ENTER)
    time.sleep(1)

time.sleep(2)

# Send Left Arrow key
kbd.send(Keycode.LEFT_ARROW)
time.sleep(1)

# Send Enter key
kbd.send(Keycode.ENTER)