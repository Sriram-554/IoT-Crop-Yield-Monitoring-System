/*
 * IoT-Based Crop Yield Monitoring System
 * ESP32 Sensor Node Firmware (Sample)
 *
 * Sensors:
 *  - Capacitive Soil Moisture (Analog)
 *  - DHT22 Temperature & Humidity
 *  - BH1750 Light Intensity
 *
 * Transmits readings to Flask backend via HTTP POST over Wi-Fi.
 */

#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <DHT.h>
#include <Wire.h>
#include <BH1750.h>

// ========== CONFIGURATION ==========
const char* WIFI_SSID     = "YOUR_WIFI_SSID";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
const char* API_ENDPOINT  = "http://YOUR_SERVER_IP:5000/api/sensor-data";
const char* DEVICE_ID     = "ESP32-Node-01";
const char* API_KEY       = "YOUR_DEVICE_API_KEY";  // Protect this credential

#define DHT_PIN       4
#define DHT_TYPE      DHT22
#define SOIL_MOISTURE_PIN 34   // ADC1 channel

DHT dht(DHT_PIN, DHT_TYPE);
BH1750 lightMeter;

unsigned long lastSendTime = 0;
const unsigned long SEND_INTERVAL = 30000;  // 30 seconds

void setup() {
  Serial.begin(115200);
  delay(1000);

  dht.begin();
  Wire.begin();
  lightMeter.begin(BH1750::CONTINUOUS_HIGH_RES_MODE);

  Serial.println("Connecting to Wi-Fi...");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWi-Fi connected. IP: " + WiFi.localIP().toString());
}

float readSoilMoisture() {
  int raw = analogRead(SOIL_MOISTURE_PIN);
  // Map raw ADC (approx 0-4095) to percentage – calibrate for your sensor
  float moisture = map(raw, 3000, 1200, 0, 100);  // Example calibration points
  return constrain(moisture, 0.0, 100.0);
}

void sendSensorData(float moisture, float temperature, float humidity, float light) {
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("Wi-Fi disconnected. Reconnecting...");
    WiFi.reconnect();
    return;
  }

  HTTPClient http;
  http.begin(API_ENDPOINT);
  http.addHeader("Content-Type", "application/json");
  http.addHeader("X-Device-ID", DEVICE_ID);
  http.addHeader("X-API-Key", API_KEY);

  StaticJsonDocument<256> doc;
  doc["device_id"]     = DEVICE_ID;
  doc["soil_moisture"] = moisture;
  doc["temperature"]   = temperature;
  doc["humidity"]      = humidity;
  doc["light"]         = light;
  doc["timestamp"]     = millis();  // Prefer NTP time in production

  String payload;
  serializeJson(doc, payload);

  int httpCode = http.POST(payload);
  if (httpCode > 0) {
    Serial.printf("HTTP Response: %d\n", httpCode);
    Serial.println(http.getString());
  } else {
    Serial.printf("HTTP Error: %s\n", http.errorToString(httpCode).c_str());
  }
  http.end();
}

void loop() {
  if (millis() - lastSendTime >= SEND_INTERVAL) {
    float moisture    = readSoilMoisture();
    float temperature = dht.readTemperature();
    float humidity    = dht.readHumidity();
    float light       = lightMeter.readLightLevel();

    if (isnan(temperature) || isnan(humidity)) {
      Serial.println("Failed to read DHT22");
    } else {
      Serial.printf("Moisture: %.1f%% | Temp: %.1f°C | Hum: %.1f%% | Light: %.0f lux\n",
                    moisture, temperature, humidity, light);
      sendSensorData(moisture, temperature, humidity, light);
    }
    lastSendTime = millis();
  }
}
