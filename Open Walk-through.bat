@echo off
rem Opens the Kitbah walk-through. The page loads floor.glb, so it needs this small local web server.
cd /d "%~dp0"
start "" http://127.0.0.1:8731/
python -m http.server 8731 --bind 127.0.0.1
