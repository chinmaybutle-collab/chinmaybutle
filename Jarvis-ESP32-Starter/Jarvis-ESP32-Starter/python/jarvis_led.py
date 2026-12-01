"""Simple desktop controller for the Jarvis ESP32 LED starter."""

from __future__ import annotations

import sys
from urllib.parse import urlparse

import requests


def normalize_base_url(address: str) -> str:
    address = address.strip()
    if not address:
        raise ValueError("ESP32 address cannot be empty.")

    if "://" not in address:
        address = "http://" + address

    parsed = urlparse(address)
    if parsed.scheme != "http" or not parsed.hostname:
        raise ValueError("Enter a local ESP32 address such as 192.168.1.50.")

    # Use only the host and optional port; ignore paths/query fragments.
    host = parsed.hostname
    port = f":{parsed.port}" if parsed.port else ""
    return f"http://{host}{port}"


def set_led(base_url: str, enabled: bool) -> bool:
    endpoint = "/on" if enabled else "/off"
    try:
        response = requests.post(base_url + endpoint, timeout=3)
        response.raise_for_status()
        print(response.json().get("message", "Command successful"))
        return True
    except requests.RequestException as exc:
        print(f"Could not reach ESP32: {exc}")
        return False
    except ValueError:
        print("ESP32 returned an unexpected response.")
        return False


def main() -> int:
    print("Jarvis ESP32 LED Controller")
    try:
        base_url = normalize_base_url(input("ESP32 IP address (e.g. 192.168.1.50): "))
    except ValueError as exc:
        print(exc)
        return 2

    try:
        while True:
            command = input("Command [on/off/quit]: ").strip().lower()
            if command in {"quit", "exit", "q"}:
                print("Goodbye.")
                return 0
            if command == "on":
                set_led(base_url, True)
            elif command == "off":
                set_led(base_url, False)
            else:
                print("Please enter on, off, or quit.")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
        return 0


if __name__ == "__main__":
    sys.exit(main())
