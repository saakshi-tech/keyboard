# keyboard
# 🔐 Door Lock System using Keypad (MicroPython)

## 📌 Project Overview
This project implements a password-based door locking system using a 4x4 matrix keypad, relay module, and buzzer controlled by a microcontroller running MicroPython.

The system allows access only when the correct password is entered. Incorrect attempts trigger a buzzer alert, making it a simple and effective embedded security solution.

---

## 🎯 Objectives
- Design a basic embedded security system  
- Interface a keypad with a microcontroller  
- Implement password-based authentication  
- Control external hardware (relay and buzzer)  

---

## 🚀 Key Features
- Secure password-based access  
- Real-time keypad scanning  
- Relay-controlled door unlocking  
- Buzzer alert for wrong attempts  
- Reset functionality using special keys  

---

## 🛠️ Hardware Requirements
- Microcontroller (ESP32 / Raspberry Pi Pico or similar)  
- 4x4 Matrix Keypad  
- Relay Module  
- Buzzer  
- Connecting wires  

---

## ⚙️ Pin Configuration

| Component        | GPIO Pins |
|----------------|-----------|
| Keypad Rows     | 0, 1, 2, 3 |
| Keypad Columns  | 4, 5, 6, 7 |
| Relay           | 8 |
| Buzzer          | 9 |

---

## 🔑 Working Principle
1. The system continuously scans keypad inputs.  
2. When a key is pressed, it is detected using row-column scanning.  
3. Numeric keys are stored as the entered password.  
4. Press `#` to validate the password:
   - If correct → Relay activates (door unlocks for 5 seconds)  
   - If incorrect → Buzzer activates (alert for 2 seconds)  
5. Press `*` to clear/reset the entered password.  

▶️ How to Run
Connect all components according to the pin configuration
Upload the code to the microcontroller
Power the system
Enter password using keypad and press #

✅ Advantages
Simple and low-cost implementation
Easy to understand and build
Low power consumption
Works without internet connectivity
Can be expanded with additional features

❌ Disadvantages
Fixed password reduces security level
No encryption or advanced protection
No logging of user access
Keypad hardware may degrade over time
Not suitable for high-security environments

📚 Applications
Home security systems
Office access control
Electronic lockers
Attendance/entry systems
Basic IoT security projects

📈 Future Enhancements
Add LCD/OLED display for user feedback
Store password in EEPROM/Flash memory
Implement OTP-based authentication
Enable Wi-Fi/Bluetooth for remote access
Add mobile app control
Introduce multi-user access system
