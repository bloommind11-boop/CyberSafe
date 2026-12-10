
# CyberSafe — Cybersecurity Learning Platform

An interactive, beginner-friendly cybersecurity education platform built with Python and Flask. Learn essential cybersecurity concepts through structured lessons, randomized quizzes, and progressive learning stages.

🌐 **Live Demo:** https://cybersafe-smhh.onrender.com/

## Features

- **30 Learning Lessons** — Explore cybersecurity across 10 progressive stages.
- **Progressive Learning** — Complete all 3 lessons in a stage to unlock the next.
- **Randomized Quizzes** — 30-question bank with 5 randomly selected questions per attempt.
- **Reduced Repetition** — Avoids repeating the immediately previous quiz set when possible.
- **Guest Mode** — Start learning without registration or login.
- **Temporary Progress** — Track learning progress using browser sessions.
- **Privacy-First Design** — No database or permanent user profiles.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| Gunicorn | Production application server |

## Project Structure

CyberSafe/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css

## Run Locally

1. Clone the repository:

   git clone https://github.com/bloommind11-boop/CyberSafe.git

2. Open the project folder:

   cd CyberSafe

3. Install dependencies:

   python -m pip install -r requirements.txt

4. Set a secure SECRET_KEY environment variable.

5. Start the application:

   python app.py

6. Open your browser:

   http://127.0.0.1:5000

## Privacy & Security

- No database or permanent user accounts are used.
- Guest progress is stored temporarily in a signed browser session cookie.
- Clearing browser site data or resetting guest progress clears the stored progress.
- Never store passwords or sensitive personal information in session data.
- Keep SECRET_KEY private and never commit it to GitHub.
- Disable Flask debug mode in production.

## Deployment

CyberSafe is deployed using Render.

For production deployment:
- Install dependencies from requirements.txt.
- Use Gunicorn to serve the Flask application.
- Configure SECRET_KEY as a private environment variable.
- Keep Flask debug mode disabled.

## Ethical Use

CyberSafe is an educational project designed to promote cybersecurity awareness and responsible digital practices.

Only assess systems that you own or have explicit permission to test.

## Future Improvements

- Additional interactive quiz formats.
- Code-based cybersecurity challenges.
- Learning analytics and score tracking.
- Optional user authentication.
- Expanded learning paths.

## Author

**Developed as a cybersecurity education and portfolio project.**

GitHub: https://github.com/bloommind11-boop

---

⭐ If you find CyberSafe useful, consider starring the repository!
