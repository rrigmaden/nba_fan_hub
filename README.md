# NBA Fan Hub

## Project Description
NBA Fan Hub is a basketball website built with Python and Flask. It allows fans to view NBA headlines, explore player statistics, check featured games, and submit a fan message.

## Features
- Home page with NBA headlines and featured games
- Players page displaying player statistics
- Games page showing featured NBA matchups
- Fan Message page with a form that processes user submissions
- Responsive design using Bootstrap 5

## Technologies Used
- Python
- Flask
- HTML and Jinja templates
- Bootstrap 5
- Gunicorn

## Project Structure
- `app.py` — Flask application and routes
- `templates/` — HTML templates for the website
- `requirements.txt` — Python dependencies
- `README.md` — Project documentation

prompt used in ChatGPT:
```csharp
I am a beginner learning Python and Flask. Build a small Flask app:
Create beginner-friendly HTML templates for a an NBA Fan Hub website: a base layout with a responsive navigation bar, an index.html home page featuring top headlines and upcoming games, and a players.html page showcasing star player stats. Keep the CSS clean and easy to read."
- app.py with app = Flask(__name__) and one route per page
- templates/base.html with a main navigation bar linking every page
  and a footer; every other page extends it with {% block content %}
- at least 3 HTML pages: index.html plus at least two more
- at least one HTML form that the app processes and responds to
- Bootstrap 5 from a CDN for styling, no other frameworks
- no database: keep data in a Python list or read it from a JSON file
- requirements.txt containing Flask and gunicorn
- end app.py with: if __name__ == "__main__": app.run(debug=True)
Write the HTML templates: the layout with a navigation bar, and the pages

Show every file with its full path, and explain each file in one
or two sentences.
```

## Notes
This project uses sample NBA information and does not require a database.
