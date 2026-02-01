"""
NTP Clock for Raspberry Pi Pico W with TM1637 6-digit display
Displays accurate time synchronized with NTP server
"""

import network
import ntptime
import machine
import time
from tm1637 import TM1637
from config import *

class NTPClock:
    def __init__(self):
        # Initialize display (adjust pins if needed)
        # Using GP14 for CLK and GP15 for DIO
        self.display = TM1637(clk=14, dio=15, brightness=BRIGHTNESS)
        self.display.clear()

        network.hostname(HOSTNAME)

        # WiFi connection
        self.wlan = network.WLAN(network.STA_IF)
        
        # Time sync tracking
        self.last_sync = 0
        self.sync_interval = SYNC_INTERVAL
        
    def connect_wifi(self):
        """Connect to WiFi network"""
        print("Connecting to WiFi...")
        self.wlan.active(True)
        self.wlan.connect(WIFI_SSID, WIFI_PASSWORD)
        
        # Show connecting animation
        dots = 0
        while not self.wlan.isconnected():
            self.display.show([dots % 8, None, None, None, None, None])
            time.sleep(0.5)
            dots += 1
            
            if dots > 30:  # Timeout after ~15 seconds
                print("WiFi connection failed!")
                self.display.clear()
                return False

        self.display.show([None, None, None, None, None, None]);

        print(f"Connected! IP: {self.wlan.ifconfig()[0]}")
        return True
    
    def sync_time(self):
        """Synchronize time with NTP server"""
        try:
            print(f"Syncing with {NTP_SERVER}...")
            ntptime.host = NTP_SERVER
            ntptime.settime()
            self.last_sync = time.time()
            print("Time synchronized!")
            return True
        except Exception as e:
            print(f"NTP sync failed: {e}")
            return False
    
    def get_local_time(self):
        """Get current time adjusted for timezone"""
        t = time.localtime(time.time() + (TIMEZONE_OFFSET * 3600))
        return t
    
    def format_time_digits(self, t):
        """Convert time tuple to 6-digit display format (HHMMSS)"""
        hour   = t[3]
        minute = '%02d' % t[4]
        second = '%02d' % t[5]
        print("localtime", hour, ":", minute, ":", second)

        # Handle 12-hour format
        if not CLOCK_FORMAT_24H:
            hour = hour % 12
            if hour == 0:
                hour = 12

        hour = '%02d' % hour
        
        # Convert to digits [H, H, M, M, S, S]
        digits = [int(x) for x in hour + minute + second]
        print(digits)

        return digits
    
    def run(self):
        """Main clock loop"""
        # Connect to WiFi
        if not self.connect_wifi():
            print("Cannot run without WiFi. Please check config.py")
            return

        # initial time sync
        if not self.sync_time():
            print("Initial sync failed. Retrying...")
            time.sleep(5)
            if not self.sync_time():
                print("Could not sync time. Exiting.")
                return
        
        print("Clock running... Press Ctrl+C to stop")
        self.display.show([1,0,0,0,0,0]);
        dots = 0
        while not self.sync_time():
            print("Syncing time...")
            self.display.show([None, dots % 8, None, None, None, None])
            time.sleep(0.5)
            dots += 1

            if dots > 30:  # Timeout after ~15 seconds
                print("Could not sync time. Exiting.")
                self.display.show([0,1,0,0,0,0])
                #self.display.clear()
                return False
        
        print("Clock running...")
        #self.display.show([0,0,1,0,0,0]);
        
        try:
            while True:
                # Check if we need to resync
                if time.time() - self.last_sync > self.sync_interval:
                    self.sync_time()
                
                # Get current time
                current_time = self.get_local_time()
                digits = self.format_time_digits(current_time)
                print(digits)

                # Show time with blinking colon
                colon = current_time[5] % 2 == 0  # Blink every second
                self.display.show(digits, colon)
                #if colon is True:
                #    self.display.show([1,1,1,0,0,0], True);
                #else:
                #    self.display.show([0,0,0,1,1,1], False);

                # Small delay
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print("\nClock stopped")
            self.display.clear()
            self.wlan.active(False)

# Run the clock
if __name__ == "__main__":
    clock = NTPClock()
    clock.run()

