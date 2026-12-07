# Minecraft Classic Offline

A local copy of the browser version of Minecraft Classic, with a small Python server that lets it run without an internet connection.

The original game is a web app. On startup it makes a request to an online configuration API. If that request fails, the game stays on the loading screen. `serve.py` serves the game from your computer and answers that request locally, so the game can start offline.

No game files are modified. The server only replaces the online API address at runtime.

## What is in this repository

- `serve.py` - the local server
- `README.md` - this file
- `LICENSE` - MIT license for the server and documentation
- `DISCLAIMER.md` - legal notice
- `.gitignore` - keeps the proprietary game files out of public git history

The Minecraft Classic game files are not distributed with this repository. If you already have a copy, keep it in the folder layout shown below. If you cloned this repository and the game folders are missing, you need to add your own local copy of the game files.

## Requirements

- Python 3.8 or newer
- A browser with WebGL
- A keyboard

## Run it

1. Open a terminal in this folder.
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

## How it works

`serve.py` does four things:

1. Serves the game page at `/`.
2. Serves the main JavaScript bundle and replaces the original online API base URL with the address you opened the page on.
3. Answers `/game/multiplayer-enabled` with a local response so the game starts.
4. Serves textures, sounds, fonts, and the level worker from the local folders.

It listens only on `127.0.0.1`, so other devices on your network cannot reach it.

## Folder layout

```
McClassic/
├── serve.py
├── README.md
├── LICENSE
├── DISCLAIMER.md
├── .gitignore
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

Do not rename the two game folders or their contents. `serve.py` looks for these exact paths.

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

## Uploading to GitHub

The game files belong to Mojang and Microsoft and are not covered by the MIT license. The included `.gitignore` excludes them by default. This means `git add .` will only add `serve.py`, the documentation, and `.gitignore`.

1. Create a new repository on GitHub, or open the repository you already created.
2. In this folder, run:

   ```bash
   git init
   git add .
   git commit -m "Add offline Minecraft Classic server and documentation"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/minecraft-classic-website-full-offline-build.git
   git push -u origin main
   ```

   Replace `YOUR_USERNAME` with your GitHub username. If your repository has a different name, use the URL shown on the repository page.

3. Keep the repository private or publish only the helper and docs unless you have permission to redistribute the game files.

If you have permission to include the game files in a private repository, remove these lines from `.gitignore`:

```
127.0.0.1_8081/
f6vFl0Es8foI.net/
```

Then add and commit the game files.

GitHub Pages only serves static files. It cannot run `serve.py`, so it cannot host a playable version of this game. You can use Pages to show this README, but to play you need to run the server on a computer.

## License and disclaimer

`serve.py` and the documentation are released under the MIT license. See `LICENSE`.

The Minecraft Classic game files are not part of that license. Read `DISCLAIMER.md` before redistributing anything.
