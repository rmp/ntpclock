"""
TM1637 LED display driver for MicroPython
Simplified driver for 6-digit displays
"""

from machine import Pin
from time import sleep_us

class TM1637:
    def __init__(self, clk, dio, brightness=3):
        self.clk = Pin(clk, Pin.OUT)
        self.dio = Pin(dio, Pin.OUT)
        self.brightness = brightness & 0x07
        
        # Digit encoding for 0-9
        self._segments = bytearray([
            0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F
        ])
    
    def _start(self):
        self.dio.value(0)
        sleep_us(10)
        self.clk.value(0)
        sleep_us(10)
    
    def _stop(self):
        self.dio.value(0)
        sleep_us(10)
        self.clk.value(1)
        sleep_us(10)
        self.dio.value(1)
    
    def _write_byte(self, data):
        for _ in range(8):
            self.clk.value(0)
            sleep_us(10)
            self.dio.value(data & 1)
            sleep_us(10)
            self.clk.value(1)
            sleep_us(10)
            data >>= 1
        
        # Wait for ACK
        self.clk.value(0)
        sleep_us(10)
        self.dio = Pin(self.dio, Pin.IN)
        sleep_us(10)
        self.clk.value(1)
        sleep_us(10)
        self.clk.value(0)
        sleep_us(10)
        self.dio = Pin(self.dio, Pin.OUT)
    
    def show(self, digits, colon=False):
        """
        Display digits on the screen
        digits: list of 6 integers (0-9) or None for blank
        colon: True to show colon between hour and minute
        """
        # Start data write command
        self._start()
        self._write_byte(0x40)  # Auto increment address
        self._stop()
        
        # Write display data
        self._start()
        self._write_byte(0xC0)  # Start at address 0
        digits = [digits[2], digits[1], digits[0], digits[5], digits[4], digits[3]] # digit mapping on my board seems rather wonky

        for i, digit in enumerate(digits):
            if digit is None:
                self._write_byte(0x00)
            else:
                value = self._segments[digit % 10]
                # Add colon to second digit (position 1)
                if colon and i == 1:
                    value |= 0x80
                self._write_byte(value)
        
        self._stop()
        
        # Set brightness and turn on
        self._start()
        self._write_byte(0x88 | self.brightness)
        self._stop()
    
    def clear(self):
        """Clear the display"""
        self.show([0,0,0,0,0,0], False)
    
    def set_brightness(self, brightness):
        """Set brightness (0-7)"""
        self.brightness = brightness & 0x07

