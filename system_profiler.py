#
# Mini System Profiler Script
# Author: Zeromus
# Date: 2025-11-20
# Purpose: Collect and display basic information about the system,
# mimicking initial evidence gathering during an incident response.
#

# 1. Import necessary built-in modules
import os        # Provides a way to interact with the operating system (e.g., getting the current user)
import platform  # Provides access to system's platform information (e.g., OS name, version)

# Define a function for clear output formatting
def print_separator():
    """Prints a clear separator line for readability."""
    print("-" * 50)

# 2. Start the main script logic
print_separator()
print("         SYSTEM PROFILER REPORT")
print_separator()

# 3. Collect and print OS information using the 'platform' module
print("[1] OPERATING SYSTEM DETAILS")

# Get the OS name (e.g., 'Windows', 'Linux', 'Darwin')
os_name = platform.system()
print(f"  > Operating System: {os_name}")

# Get the OS version (e.g., '10.0.22621' for Windows, kernel version for Linux)
os_version = platform.version()
print(f"  > OS Version:       {os_version}")

# Get the architecture (e.g., 'AMD64', 'x86_64')
os_arch = platform.machine()
print(f"  > Architecture:     {os_arch}")

# 4. Collect and print Host and User information using 'platform' and 'os' modules
print_separator()
print("[2] HOST & USER DETAILS")

# Get the network name of the computer (Hostname)
hostname = platform.node()
print(f"  > Hostname:         {hostname}")

# Get the logged-in user account name (varies slightly by OS)
# For Windows, 'USERNAME' is common. For Linux/macOS, 'USER' or 'LOGNAME'.
# We use os.getlogin() for the most reliable cross-platform current user name.
try:
    current_user = os.getlogin()
except OSError:
    # Fallback if os.getlogin() fails (e.g., in some automated environments)
    current_user = os.environ.get('USERNAME') or os.environ.get('USER')
    
print(f"  > Current User:     {current_user}")

# 5. Print a final confirmation message
print_separator()
from datetime import datetime
print("Report Generated:", datetime.now())
print("="*40)
print(" Zyphus CyberDefense - System Profile ")
print("="*40)
print_separator()