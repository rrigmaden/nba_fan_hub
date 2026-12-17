from flask import Flask, render_template, request

app = Flask(__name__)

# Sample player data from the 2025-26 regular season.
# Points, rebounds, and assists are averages per game.
players = [
    {
        "name": "Luka Doncic",
        "team": "Los Angeles Lakers",
        "points": 33.5,
        "rebounds": 7.7,
        "assists": 8.3
    },
    {
        "name": "Shai Gilgeous-Alexander",
        "team": "Oklahoma City Thunder",
        "points": 31.1,
        "rebounds": 4.3,
        "assists": 6.6
    },
    {
        "name": "Nikola Jokic",
        "team": "Denver Nuggets",
        "points": 27.7,
        "rebounds": 12.9,
        "assists": 10.7
    },
    {
        "name": "Anthony Edwards",
        "team": "Minnesota Timberwolves",
        "points": 28.8,
        "rebounds": 5.0,
        "assists": 3.7
    }
]

# Sample upcoming games for December 25, 2026.
# Times are Eastern Time (ET).
games = [
    {
        "date": "December 25",
        "home": "New York Knicks",
        "away": "San Antonio Spurs",
        "time": "12:00 PM ET"
    },
    {
        "date": "December 25",
        "home": "Boston Celtics",
        "away": "Miami Heat",
        "time": "2:30 PM ET"
    },
    {
        "date": "December 25",
        "home": "Los Angeles Lakers",
        "away": "Philadelphia 76ers",
        "time": "5:00 PM ET"
    },
    {
        "date": "December 25",
        "home": "Minnesota Timberwolves",
        "away": "Oklahoma City Thunder",
        "time": "8:00 PM ET"
    },
    {
        "date": "December 25",
        "home": "Golden State Warriors",
        "away": "Denver Nuggets",
        "time": "10:30 PM ET"
    }
]

# Sample headlines for the home page.
headlines = [
    {
        "title": "Christmas Day Basketball Is Almost Here",
        "category": "Upcoming Games",
        "description": "Get ready for five NBA matchups on December 25."
    },
    {
        "title": "Stars to Watch This Season",
        "category": "Players",
        "description": "Explore the numbers behind some of the league's top players."
    },
    {
        "title": "Your Guide to the NBA Season",
        "category": "Fan Guide",
        "description": "Keep up with teams, matchups, and player performances."
    }
]


@app.route("/")
def index():
    return render_template(
        "index.html",
        headlines=headlines,
        games=games[:3]
    )


@app.route("/players")
def players_page():
    return render_template("players.html", players=players)


@app.route("/games")
def games_page():
    return render_template("games.html", games=games)


@app.route("/fan-message", methods=["GET", "POST"])
def fan_message():
    message = None
    error = None

    if request.method == "POST":
        fan_name = request.form.get("fan_name", "").strip()
        favorite_team = request.form.get("favorite_team", "").strip()
        comment = request.form.get("comment", "").strip()

        if not fan_name or not favorite_team or not comment:
            error = "Please fill out every field."
        else:
            message = (
                f"Thanks, {fan_name}! "
                f"Your support for the {favorite_team} has been received."
            )

    return render_template(
        "fan_message.html",
        message=message,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)