# CyberSafe — Guest Edition

## Features
- 30 cybersecurity awareness lessons in 10 stages of 3 lessons.
- Complete all 3 lessons in a stage to unlock the next stage.
- 30-question bank; each quiz selects 5 random questions.
- Avoids repeating the immediately previous quiz set when possible.
- Guest-only: no accounts, login, database or permanent profiles.
- Temporary progress and previous quiz selection live in a signed browser session cookie.

## Run
1. Open this folder in VS Code.
2. In the terminal run:
   `python -m pip install -r requirements.txt`
3. Run:
   `python app.py`
4. Open `http://127.0.0.1:5000`

## Privacy
No database is created or used. Temporary progress is held in a signed browser session cookie, not a permanent server-side account. Do not put passwords or sensitive information in the session. Clearing site data or using Reset guest progress clears the temporary progress.

## Deployment
Set a long random `SECRET_KEY` environment variable and disable Flask debug mode before public deployment. This is an educational project. Only test systems you own or have explicit permission to assess.
