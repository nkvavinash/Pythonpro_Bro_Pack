# Pythonpro_Bro_Pack

Collection of Python projects and scripts for learning and automation. Inspired by BroCode tutorials and personal projects like the alarm clock. [1][2][3]

## 🚀 Quick Start

Clone the repo and explore projects:
```bash
git clone https://github.com/nkvavinash/Pythonpro_Bro_Pack.git
cd Pythonpro_Bro_Pack
```
Install common dependencies:
```bash
pip install pygame requests pushbullet.py
```

## 📁 Projects

| Project | Description | Key Libraries |
|---------|-------------|---------------|
| Alarm Clock (`Alarm.py`) | Set time-based alarm with MP3 sound on laptop; extendable to mobile notifications. | pygame, datetime |
| Push Notifications | Send alarms/notifications to phone via Pushbullet or ntfy.sh. | requests, pushbullet.py |
| Other BroCode-inspired | Games (Mad Libs, Calculator, Quiz), loops, OOP examples (coming soon). | Standard Python |

## 📋 Requirements

- Python 3.8+
- pygame (for sound): `pip install pygame`
- For mobile alarms: Pushbullet app + `pip install pushbullet.py`

**Mac note**: Use `python3 -m pip install pygame` if issues. [4]

## 🛠️ Usage Examples

### Run Alarm
```bash
python Alarm.py
```
Enter time like `06:00`. Needs `Morning.mp3` in folder.

### Send Phone Alarm (Pushbullet)
Add to script:
```python
import pushbullet
pb = pushbullet.PushBullet("YOUR_TOKEN")
pb.push_note("Wake up!", "Alarm time!")
```

## 🔮 Future Plans
- Mobile-first alarm app (Android Kivy).
- GUI with Tkinter/PyQt.
- More BroCode projects: Banking sim, Hangman, Slot machine. [1]
- Automation workflows with n8n integration.

## 🤝 Contributing
Fork, add your Python project, PR with description.

## 📄 License
MIT License - feel free to use and modify.

