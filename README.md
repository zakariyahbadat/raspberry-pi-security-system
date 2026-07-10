# Raspberry Pi Security System

PIR motion detection alarm built with a Raspberry Pi 3B.

## Hardware
- Raspberry Pi 3B
- HC-SR501 PIR motion sensor
- Active buzzer

## Features
- Motion detection with PIR sensor
- Buzzer alarm on motion trigger
- Terminal logging of motion events

## Wiring

### PIR
| PIR | Pi Pin |
|-----|--------|
| VCC | Pin 2 (5V) |
| GND | Pin 6 |
| OUT | Pin 11 (GPIO 17) |

### Buzzer
| Buzzer | Pi Pin |
|--------|--------|
| + | Pin 12 (GPIO 18) |
| - | Pin 14 (GND) |

## Setup
```bash
source ~/pienv/bin/activate
python pir_alarm.py
```

## Roadmap
- [ ] Email or Telegram notification on motion detection
- [ ] Camera module integration for photo on trigger
- [ ] Timestamp logging to CSV
- [ ] Web dashboard showing motion history
- [ ] Multiple zones with multiple PIR sensors

## Author
Zakariyah — London, 2026# raspberry-pi-security-system
