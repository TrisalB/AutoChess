#include <Arduino.h>
#include <Preferences.h>
#include <Adafruit_NeoPixel.h>

Const uint8_t NUM_ROWS = 8;
Const uint8_t NUM_COLS = 8;
Const uint8_t NUM_SQUARES = 8;

const int16_t DETECT_DELTA = 140;
const int16_t DEFAULT_NEUTRAL = 1850;

#define LED_PIN 18
#define LED_COUNT 64
const uint8_t LED_BRIGHTNESS = 64;

#define MUX_ROW_A 25
#define MUX_ROW_B 26
#define MUX_ROW_C 27
#define MUX_ROW_EN 14

#define MUX_COL_A 32
#define MUX_COL_B 33
#define MUX_COL_C 4
#define ANALOG_PIN 35

Preferences perfs;
Adafruit_NeoPixel strip(LED_COUNT, LED_PIN, NEO_GRB + NEO_KHZ800);

int16_t neutralBaseline[NUM_ROWS][NUM_COLS];
bool boardState[NUM_ROWS][NUM_COLS];
bool lastStableStable[NUM_ROWS][NUM_COLS];
uint32_t lastDebounceTime[NUM_ROWS][NUM_COLS];
const uint32_t DEBOUNCE_DELAY_MS = 25;

  //  MULTIPLEXOR -- AI CODE

void selectRow(uint8_t row) {
  digitalWrite(MUX_ROW_A, (row & 0x01) ? HIGH : LOW);
  digitalWrite(MUX_ROW_B, (row & 0x02) ? HIGH : LOW);
  digitalWrite(MUX_ROW_C, (row & 0x04) ? HIGH : LOW);
}

void selectCol(uint8_t col) {
  digitalWrite(MUX_COL_A, (col & 0x01) ? HIGH : LOW);
  digitalWrite(MUX_COL_B, (col & 0x02) ? HIGH : LOW);
  digitalWrite(MUX_COL_C, (col & 0x04) ? HIGH : LOW);
}

int16_t readSquare(uint8_t row, uint8_t col) {
  selectRow(row);
  selectCol(col);
  delayMicroseconds(12);
  return analogRead(ANALOG_PIN);
}

void loadCalibration() {
  prefs.begin("chessbot", true);
  for (uint8_t r = 0; r < NUM_ROWS; r++) {
    for (uint8_t c = 0; c < NUM_COLS; c++) {
      char key[8];
      snprintf(key, sizeof(key), "c_%u_%u", r, c);
      neutralBaseline[r][c] = prefs.getShort(key, DEFAULT_NEUTRAL);
    }
  }
  prefs.end();
}

// CALIBRATION - HUMAN

void calibrate() {
  prefs.begin("chessbot", false);
  for (uint8_t r = 0; r < NUM_ROWS; r++) {
    for (uint8_t c = 0; c < NUM_COLS; c++) {
      int32_t accumulator = 0;
      const uint8_t SAMPLES = 16;
      for (uint8_t s = 0; s < SAMPLES; s++) {
        accumulator += readSquare(r, c);
        delayMicroseconds(50);
      }
      int16_t avg = (int16_t)(accumulator / SAMPLES);
      neutralBaseline[r][c] = avg;
      char key[8];
      snprintf(key, sizeof(key), "c_%u_%u", r, c);
      prefs.putShort(key, avg);
    }
  }
  prefs.end();
}

  // SERIAL LINE & DEBOUNCE -- AI CODE

String readSerialLine() {
  static String inputBuffer = "";
  while (Serial.available() > 0) {
    char ch = (char)Serial.read();
    if (ch == '\n' || ch == '\r') {
      if (inputBuffer.length() > 0) {
        String completeLine = inputBuffer;
        inputBuffer = "";
        return completeLine;
      }
    } else {
      inputBuffer += ch;
    }
  }
  return "";
}

String waitForMoveLine() {
  while (true) {
    String line = readSerialLine();
    if (line.length() > 0) {
      return line;
    }
    delay(1);
  }
}

  void updateLiftOverlay() {
    uint32_t now = millis();
    for (uint8_t r = 0; r < NUM_ROWS; r++) {
    for (uint8_t c = 0; c < NUM_COLS; c++) {
        int16_t rawVal = readSquare(r, c);
        bool isPresent = abs(rawVal - neutralBaseline[r][c]) > DETECT_DELTA;

      if (isPresent != lastStableState[r][c]) {
        if ((now - lastDebounceTime[r][c]) > DEBOUNCE_DELAY_MS) {
          lastStableState[r][c] = isPresent;
          boardState[r][c] = isPresent;
          lastDebounceTime[r][c] = now;

          char colChar = 'a' + c;
          char rowChar = '1' + r;
          Serial.printf("EVENT %s %c%c\n", isPresent ? "PLACE" : "LIFT", colChar, rowChar);
        }
      } else {
        lastDebounceTime[r][c] = now;
      }
    }
  }
  }

  void pollSerial() {
    String cmd = readSerialLine();
    if (cmd.length() > 0) {
      extern void handleCommand(String c);
      handleCommand(cmd);
    }
  }
