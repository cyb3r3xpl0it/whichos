#!/usr/bin/python3
"""whichos - guess a remote host's OS from the TTL of a single ping reply."""

import re
import subprocess
import sys


class Colors:
    PURPLE = "\033[95m"
    BLUE = "\033[94m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    DARKCYAN = "\033[36m"
    UNDERLINE = "\033[4m"
    BOLD = "\033[1m"
    ENDC = "\033[0m"


# (inclusive upper TTL bound, OS label). Checked in order.
TTL_RANGES = [
    (64, "Linux"),
    (128, "Windows"),
    (255, "Solaris/AIX"),
]


def usage(message=None):
    if message:
        print(f"{Colors.RED}[!] {message}{Colors.ENDC}")
    print(
        f"{Colors.DARKCYAN}\n[{Colors.YELLOW}!{Colors.DARKCYAN}]"
        f"{Colors.YELLOW} Use: python3 {sys.argv[0]} <IP-address>\n{Colors.ENDC}"
    )
    sys.exit(1)


def get_ttl(ip_address):
    """Return the TTL from a single ping reply, or None if unavailable."""
    try:
        proc = subprocess.run(
            ["ping", "-c", "1", ip_address],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return None

    if proc.returncode != 0:
        return None

    match = re.search(r"ttl=(\d{1,3})", proc.stdout.decode("utf-8", "replace"), re.IGNORECASE)
    return int(match.group(1)) if match else None


def guess_os(ttl):
    for upper_bound, label in TTL_RANGES:
        if ttl <= upper_bound:
            return label
    return "Unknown"


def main():
    if len(sys.argv) != 2:
        usage()

    ip_address = sys.argv[1]
    ttl = get_ttl(ip_address)

    if ttl is None:
        usage(f"No ping reply from {ip_address} (host unreachable or no TTL found).")

    os_name = guess_os(ttl)
    print(f"{Colors.BOLD}\n{ip_address} -> {Colors.GREEN}{os_name}\n{Colors.ENDC}")


if __name__ == "__main__":
    main()
