import socket
from threading import Thread

# Function to scan a single port on the target host
def scan_port(target, port):
    # Create a TCP socket (IPv4 + TCP)
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Set timeout to prevent long waits on unresponsive ports
    s.settimeout(1)

    # connect_ex() returns 0 if the connection is successful (port is open)
    result = s.connect_ex((target, port))

    # If result is 0, the port is open
    if result == 0:
        print(f"Port {port} is OPEN")

    # Close the socket after scanning the port
    s.close()


# Prompt user to enter the target IP address
print("Please enter an IP Address to scan.")
target = input("> ")

# Display scan banner
print("*" * 40)
print("* Scanning: " + target + " *")
print("*" * 40)

# List to store thread objects
threads = []

# Scan ports from 1 to 1024 (well-known ports)
for port in range(1, 1025):
    # Create a new thread for each port scan
    t = Thread(target=scan_port, args=(target, port))
    threads.append(t)

    # Start the thread
    t.start()

# Wait for all threads to complete before exiting
for t in threads:
    t.join()

# Indicate that the scan has finished
print("Scan completed.")
