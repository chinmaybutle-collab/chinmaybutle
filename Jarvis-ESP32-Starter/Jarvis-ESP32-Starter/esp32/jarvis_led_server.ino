#include <WiFi.h>
#include <WebServer.h>

const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";

constexpr int LED_PIN = 2; // Change to the GPIO used by your LED.
WebServer server(80);

void sendStatus(int code, const String& message) {
  server.send(code, "application/json", "{\"message\":\"" + message + "\"}");
}

void handleRoot() {
  sendStatus(200, "Jarvis ESP32 LED server is running");
}

void handleOn() {
  digitalWrite(LED_PIN, HIGH);
  sendStatus(200, "LED is on");
}

void handleOff() {
  digitalWrite(LED_PIN, LOW);
  sendStatus(200, "LED is off");
}

void setup() {
  Serial.begin(115200);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);

  Serial.print("Connecting to Wi-Fi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println();
  Serial.print("ESP32 IP address: ");
  Serial.println(WiFi.localIP());

  server.on("/", HTTP_GET, handleRoot);
  server.on("/on", HTTP_POST, handleOn);
  server.on("/off", HTTP_POST, handleOff);
  server.begin();
  Serial.println("HTTP server started");
}

void loop() {
  server.handleClient();
}
