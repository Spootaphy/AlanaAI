
# Alana — Local AI Assistant (Prototype)

## Features (this build)
- Dark purple theme across all GUIs.
- Main window with sidebar tabs (Chat, Tools, Logs, Settings).
- Voice output via local TTS (pyttsx3).
- Trusted sources (hardcoded) and placeholder source-indicator row.
- Tools window (separate) launching:
  - Packet Sniffer (built-in, requires scapy if you want live capture)
  - Zenmap/Nmap, hping3, whois, dig, traceroute, tshark — via system binaries if installed.
- Packet Sniffer exports JSON/CSV/TXT; start/stop; BPF filter input.
- Package/Menu scaffolding for 6-agent architecture.

## Install
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Notes
- To run external tools (nmap, hping3, etc.) you must install them on your OS separately.
- Packet capture may require admin privileges (or grant CAP_NET_RAW on Linux).
- Official logos are not bundled; add PNGs under assets/logos matching names in `alana/trusted.py` if desired.
