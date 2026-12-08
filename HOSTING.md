# Uruchomienie bota na serwerze (24/7)

Instrukcja dla osoby, która uruchamia bota na swoim serwerze z Linuksem (Ubuntu/Debian).
Potrzebny jest Python **3.10 lub nowszy** (Ubuntu 22.04+ / Debian 12+ mają go od razu).

Token bota dostajesz od właściciela bota prywatnie. **Token jest hasłem bota:** nie wklejaj go
nigdzie publicznie i nie dodawaj do repozytorium.

## 1. Instalacja

```bash
sudo apt update && sudo apt install -y python3 python3-venv git nano
git clone https://github.com/DSSDLizzy/discord-meme-bot ~/discord-meme-bot
cd ~/discord-meme-bot
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## 2. Token

```bash
nano .env
```
Wpisz jedną linię (zamiast `TOKEN` wklej token bota), zapisz: Ctrl+O, Enter, wyjdź: Ctrl+X.
```
DISCORD_TOKEN=TOKEN
```
Potem ogranicz dostęp do pliku:
```bash
chmod 600 .env
```

## 3. Test

```bash
.venv/bin/python bot.py
```
Ma się pojawić `Bot działa jako ...`. Napisz na Discordzie `pls meme`, sprawdź odpowiedź,
potem zatrzymaj bota: Ctrl+C.

## 4. Działanie na stałe (start po restarcie serwera, restart po błędzie)

```bash
sudo tee /etc/systemd/system/meme-bot.service > /dev/null <<EOF
[Unit]
Description=Discord meme bot
After=network-online.target
Wants=network-online.target

[Service]
User=$USER
WorkingDirectory=$HOME/discord-meme-bot
ExecStart=$HOME/discord-meme-bot/.venv/bin/python bot.py
Environment=PYTHONUNBUFFERED=1
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable --now meme-bot
```

## Przydatne polecenia

| Co | Polecenie |
|---|---|
| Czy działa | `systemctl status meme-bot` |
| Logi na żywo (wyjście: Ctrl+C) | `journalctl -u meme-bot -f` |
| Restart | `sudo systemctl restart meme-bot` |
| Zatrzymanie | `sudo systemctl stop meme-bot` |
| Aktualizacja do nowej wersji | `cd ~/discord-meme-bot && git pull && sudo systemctl restart meme-bot` |
| Nowy token | `nano ~/discord-meme-bot/.env`, potem restart |

Bot może działać tylko w **jednym miejscu naraz**. Jeśli działa też na innym komputerze,
na `pls meme` przyjdą dwa memy – wyłącz go tam.
