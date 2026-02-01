# Configuration file for NTP Clock
# Edit these settings to match your setup

# WiFi Settings
WIFI_SSID     = "your-ssid-here"
WIFI_PASSWORD = "your-password-here"
HOSTNAME      = "ntpclock"

# NTP Settings
NTP_SERVER      = "pool.ntp.org" # Can be changed to time.google.com, time.nist.gov, etc.
TIMEZONE_OFFSET = 0              # Offset from UTC in hours (e.g., -5 for EST, 1 for CET)
SYNC_INTERVAL   = 3600           # 3600 = sync every hour

# Display Settings
BRIGHTNESS       = 3     # 0-7, where 7 is brightest
CLOCK_FORMAT_24H = True  # True for 24-hour, False for 12-hour format

