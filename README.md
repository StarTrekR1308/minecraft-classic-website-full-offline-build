# Minecraft Classic Offline

A complete offline copy of the browser version of Minecraft Classic, with a small Python server so it runs without an internet connection.

The original game is a web app. On startup it checks an online configuration API. If the check fails, the game stays on the loading screen. The included `serve.py` serves the game from your computer and answers the check locally, so the game starts offline.

No game files are modified. The server only replaces the online API address at runtime.

## Other editions

- Local-only edition, this PC only: https://github.com/StarTrekR1308/minecraft-classic-website-full-offline-build
- LAN edition, ZIP and terminal server: https://github.com/StarTrekR1308/minecraft-classic-lan
- Local, Network & QR edition, standalone app: https://github.com/StarTrekR1308/minecraft-classic-local-network-qr
- LAN multiplayer edition, standalone app: https://github.com/StarTrekR1308/minecraft-classic-lan-multiplayer

## Download and install

1. On the GitHub page, click **Code** and then **Download ZIP**.
2. Extract the ZIP file.
3. Move the extracted folder anywhere you want.
4. Keep all files and folders together. Do not rename or remove anything inside the folder.

## Requirements

- Python 3.8 or newer
- A browser with WebGL
- A keyboard

Python is usually already installed on macOS and Linux. On Windows, install it from python.org and enable "Add Python to PATH".

## Run the game

1. Open a terminal in the folder.
2. Start the server:

   macOS / Linux:

   ```bash
   python3 serve.py
   ```

   Windows:

   ```bat
   py serve.py
   ```

3. Open the address printed by the server:

   ```
   http://127.0.0.1:8123/
   ```

4. Click the start button and play.

Keep the terminal window open while you play. Press `Ctrl+C` to stop the server.

To use another port:

```bash
python3 serve.py --port 8124
```

Then open `http://127.0.0.1:8124/`.

## What the folder contains

```
McClassic/
├── serve.py
├── README.md
├── LICENSE
├── DISCLAIMER.md
├── 127.0.0.1_8081/
│   └── dl/
│       ├── url=...classic.minecraft.net...html
│       └── assets/
│           ├── textures/
│           ├── sounds/
│           └── js/RandomLevelWorker.js
└── f6vFl0Es8foI.net/
    └── assets/
        ├── css/
        ├── js/BVewp392e4F5.js
        ├── fonts/
        └── textures/background.jpg
```

The two folders `127.0.0.1_8081` and `f6vFl0Es8foI.net` contain the original game files. `serve.py` expects them at these exact paths.

## How it works

`serve.py` does four things:

1. Serves the game page at `/`.
2. Serves the main JavaScript bundle and replaces the original online API base URL with the local address.
3. Answers `/game/multiplayer-enabled` with a local response so the game starts.
4. Serves textures, sounds, fonts, and the level worker from the local folders.

It listens only on `127.0.0.1`, so other devices on your network cannot reach it.

## Offline use

Once the server is running, you can disconnect from the internet. The page and all game assets come from localhost. The local API response replaces the only online request the game needs at startup.

## Saves

The game saves the world in browser local storage for the address you use. `http://127.0.0.1:8123` and `http://127.0.0.1:8124` are different origins and have separate saves.

Keep the same port if you want to keep using the same world. Clearing the site data for `127.0.0.1:8123` deletes the save.

## Troubleshooting

**The page is blank or stays on the loading screen.**

Open `http://127.0.0.1:8123/` from the server. Do not open the HTML file directly from Finder or Explorer. Browsers block the worker and local API requests on `file://` pages.

**The browser cannot connect.**

The server is not running, or it is on a different port. Check the terminal for errors.

**Port 8123 is already in use.**

Run `python3 serve.py --port 8124` and open `http://127.0.0.1:8124/`.

**The game says WebGL is not supported.**

Update your browser and enable hardware acceleration.

**No sound.**

Click inside the game once. Browsers only start audio after a user interaction.

**The game is slow.**

Close other tabs and apps. The game uses WebGL and needs a reasonably modern GPU.

## Credits

The gathered Minecraft Classic files used in this build came from a McClassic.zip shared by AwesomeDragon97:

https://www.mediafire.com/file/n6pkltd2kypv25d/McClassic.zip/file

## License and disclaimer

`serve.py` and the documentation are released under the MIT license. See `LICENSE`.

The Minecraft Classic game files are not part of that license. Read `DISCLAIMER.md` before redistributing anything.
