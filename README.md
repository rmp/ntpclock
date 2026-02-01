# NTP Clock for Raspberry Pi Pico W

A simple, maintainable NTP-synchronized clock using a TM1637 6-digit display.

## Hardware Requirements

- Raspberry Pi Pico W
- TM1637 6-digit display module
- Jumper wires

## Wiring

Connect the TM1637 display to your Pico W:

```
TM1637 Display    →    Raspberry Pi Pico W
─────────────────────────────────────────
VCC               →    3V3 (Pin 36)
GND               →    GND (Pin 38)
CLK               →    GP14 (Pin 19)
DIO               →    GP15 (Pin 20)
```

**Note**: You can use different GPIO pins by editing the pin numbers in `main.py` (line 19).

## Installation

1. Install MicroPython on your Pico W if you haven't already
   - Download from: https://micropython.org/download/rp2-pico-w/
   - Hold BOOTSEL button while connecting to PC
   - Copy the .uf2 file to the drive

2. Copy these files to your Pico W using Thonny or your preferred method:
   - `config.py`
   - `tm1637.py`
   - `main.py`

3. Edit `config.py` with your settings:
   - WiFi SSID and password
   - NTP server (optional, defaults to pool.ntp.org)
   - Timezone offset from UTC
   - Display brightness (0-7)
   - 12 or 24-hour format

## Configuration Examples

### Example 1: New York (EST/EDT)
```python
TIMEZONE_OFFSET = -5  # EST (use -4 for EDT)
NTP_SERVER = "time.nist.gov"
```

### Example 2: London (GMT/BST)
```python
TIMEZONE_OFFSET = 0  # GMT (use 1 for BST)
NTP_SERVER = "pool.ntp.org"
```

### Example 3: Tokyo (JST)
```python
TIMEZONE_OFFSET = 9
NTP_SERVER = "ntp.nict.jp"
```

## Usage

### Run the clock:
In Thonny, open `main.py` and click Run, or from REPL:
```python
import main
```

### Auto-start on boot (optional):
Rename `main.py` to `boot.py` or create a `boot.py` that imports main:
```python
import main
```

## Features

- ✓ Automatic NTP time synchronization
- ✓ Configurable NTP server
- ✓ Timezone offset support
- ✓ 12 or 24-hour format
- ✓ Blinking colon separator
- ✓ Automatic hourly resync
- ✓ Adjustable brightness
- ✓ Connection status animation

## Display Format

The 6 digits show: **HH:MM:SS**
- First two digits: Hours
- Middle two digits: Minutes
- Last two digits: Seconds
- Colon blinks every second

## Troubleshooting

**WiFi won't connect:**
- Double-check SSID and password in `config.py`
- Make sure you're using 2.4GHz WiFi (Pico W doesn't support 5GHz)
- Check that WiFi credentials don't have special characters that need escaping

**Display shows all zeros:**
- Check wiring connections
- Verify correct GPIO pins in code
- Try adjusting brightness in `config.py`

**Time is wrong:**
- Adjust `TIMEZONE_OFFSET` in `config.py`
- Remember to account for daylight saving time
- Verify NTP server is accessible from your network

**Display not updating:**
- Check that Pico W is connected to WiFi
- Verify NTP server is reachable
- Check REPL for error messages

## Code Structure

- `config.py` - User configuration (WiFi, NTP, display settings)
- `tm1637.py` - Display driver (no changes needed)
- `main.py` - Main application logic

## Customization

### Change GPIO pins:
Edit line 19 in `main.py`:
```python
self.display = TM1637(clk=14, dio=15, brightness=BRIGHTNESS)
```

### Change sync interval:
Edit line 24 in `main.py`:
```python
self.sync_interval = 3600  # seconds (3600 = 1 hour)
```

### Change colon blink pattern:
Edit line 99 in `main.py`:
```python
colon = current_time[5] % 2 == 0  # Currently blinks every second
```

## License

This code is provided as-is for personal and educational use.
