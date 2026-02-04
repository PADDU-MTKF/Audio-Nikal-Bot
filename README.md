# 🎵 Audio-Nikal-Bot

A lightweight **Telegram automation bot** for downloading, trimming, and delivering audio or video files directly to a Telegram chat.

`audio_nikal_bot` is designed to be minimal, fast, and easy to deploy on low-resource systems like **Linux servers or Raspberry Pi**. It listens for specific commands and media links, processes them using industry-standard tools, and sends the final output back to the chat.

---

## ✨ Features

- Telegram bot command interface
- Download audio from supported platforms using `yt-dlp`
- Download full videos when required
- Trim audio using precise timestamps
- Automatically send processed files back to Telegram chat
- Secure configuration via environment variables
- Lightweight and suitable for Raspberry Pi / VPS

---

## 🧠 How It Works

1. Bot polls Telegram for new messages  
2. Detects supported commands and links  
3. Downloads media using `yt-dlp`  
4. Optionally trims audio using `ffmpeg`  
5. Sends the processed file back to the configured chat  

---

## 📦 Quick Setup (Linux / Raspberry Pi)

```bash
python -m venv .venv
source .venv/bin/activate
pip install requests mysql-connector-python
```

### Install system dependencies

```bash
sudo apt update && sudo apt install -y ffmpeg
```

### Install yt-dlp

```bash
pip install yt-dlp
```

---

## ▶️ Running the Bot

- **Start**
  ```bash
  python start.py
  ```

- **Stop**
  ```bash
  python kill.py
  ```

---

## 📌 Supported Commands

| Command      | Description |
|-------------|-------------|
| `/getaudio` | Download audio from a link |
| `/getvideo` | Download video from a link |
| `/trim`     | Trim audio using timestamps |

---

## 🛠️ Tech Stack
<p align="left">
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" width="32" title="Python"/>
  <img src="https://upload.wikimedia.org/wikipedia/commons/8/82/Telegram_logo.svg" width="32" title="Telegram"/>
  <img src="https://upload.wikimedia.org/wikipedia/en/c/cb/Raspberry_Pi_Logo.svg" width="32" title="Raspberry Pi"/>
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg" width="32" title="Linux VPS"/>
</p>

- **Python 3.x**
- **Telegram Bot API**
- **yt-dlp**
- **FFmpeg**
- **Requests**
- **Linux / Raspberry Pi**

---



> This project was built in **2022**, during my **early development career**
