# Jarvis ESP32 Starter

A small, beginner-friendly example showing how a desktop Python assistant can control an LED connected to an ESP32 over your local Wi-Fi network.

## What it does

- Hosts a tiny HTTP server on the ESP32.
- Lets the Python desktop script switch the LED on and off.
- Keeps the example local to your own Wi-Fi network.
- Provides a simple starting point for adding voice commands to a Jarvis-style assistant.

> This is a starter project, not a finished AI assistant. It does not include speech recognition or an LLM.

## Hardware

- ESP32 development board
- LED
- 220Ω to 330Ω resistor
- Breadboard and jumper wires

Connect **GPIO 2 -> resistor -> LED anode (+)** and LED cathode (-) to **GND**. Some ESP32 boards have a built-in LED on GPIO 2; if yours does, you may not need an external LED. Check your board's pinout.

## 1. Upload the ESP32 firmware

1. Install Arduino IDE and the ESP32 board package.
2. Open `esp32/jarvis_led_server.ino`.
3. Replace `YOUR_WIFI_NAME` and `YOUR_WIFI_PASSWORD`.
4. Select your ESP32 board and COM port.
5. Upload the sketch.
6. Open Serial Monitor at 115200 baud and note the IP address printed.

## 2. Run the desktop controller

Install Python 3.10 or newer, then run:

```bash
cd python
python -m pip install -r requirements.txt
python jarvis_led.py
```

When prompted, enter the ESP32 IP address from Serial Monitor. Type `on`, `off`, or `quit`.

## 3. Connect it to your existing Jarvis

Call `set_led(True)` when your assistant recognizes an approved “turn on the light” command, and `set_led(False)` for “turn off the light”. Keep the ESP32 IP address in a local configuration file or environment variable; do not commit Wi-Fi passwords or private credentials.

## Network and safety notes

- Your computer and ESP32 must be on the same trusted local Wi-Fi network.
- This demo uses plain HTTP and has no authentication. Do not expose it to the public internet or use it on an untrusted network.
- For a real home-automation deployment, add authentication, input validation, and network isolation.
- Never connect an LED directly to mains electricity. Use only low-voltage components for this project.

## Project structure

```text
Jarvis-ESP32-Starter/
├── README.md
├── LICENSE
├── .gitignore
├── esp32/
│   └── jarvis_led_server.ino
└── python/
    ├── jarvis_led.py
    └── requirements.txt
```

## Contributing

Issues and pull requests are welcome. Please describe the hardware tested, board model, and steps to reproduce any bug. Only submit work you wrote or are authorized to contribute.

## License

MIT. See `LICENSE`.
