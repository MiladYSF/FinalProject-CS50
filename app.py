from flask import Flask, render_template, request, redirect, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash

import sqlite3

app = Flask(__name__)
app.secret_key = "milmil7109114sramos"

COUNTRIES = [
    "Afghanistan",
    "Albania",
    "Algeria",
    "Andorra",
    "Angola",
    "Antigua and Barbuda",
    "Argentina",
    "Armenia",
    "Australia",
    "Austria",
    "Azerbaijan",
    "Bahamas",
    "Bahrain",
    "Bangladesh",
    "Barbados",
    "Belarus",
    "Belgium",
    "Belize",
    "Benin",
    "Bhutan",
    "Bolivia",
    "Bosnia and Herzegovina",
    "Botswana",
    "Brazil",
    "Brunei",
    "Bulgaria",
    "Burkina Faso",
    "Burundi",
    "Cabo Verde",
    "Cambodia",
    "Cameroon",
    "Canada",
    "Central African Republic",
    "Chad",
    "Chile",
    "China",
    "Colombia",
    "Comoros",
    "Congo (Republic of the)",
    "Congo (Democratic Republic of the)",
    "Costa Rica",
    "Côte d’Ivoire",
    "Croatia",
    "Cuba",
    "Cyprus",
    "Czechia",
    "Denmark",
    "Djibouti",
    "Dominica",
    "Dominican Republic",
    "Ecuador",
    "Egypt",
    "El Salvador",
    "Equatorial Guinea",
    "Eritrea",
    "Estonia",
    "Eswatini",
    "Ethiopia",
    "Fiji",
    "Finland",
    "France",
    "Gabon",
    "Gambia",
    "Georgia",
    "Germany",
    "Ghana",
    "Greece",
    "Grenada",
    "Guatemala",
    "Guinea",
    "Guinea-Bissau",
    "Guyana",
    "Haiti",
    "Honduras",
    "Hungary",
    "Iceland",
    "India",
    "Indonesia",
    "Iran",
    "Iraq",
    "Ireland",
    "Israel",
    "Italy",
    "Jamaica",
    "Japan",
    "Jordan",
    "Kazakhstan",
    "Kenya",
    "Kiribati",
    "Kuwait",
    "Kyrgyzstan",
    "Laos",
    "Latvia",
    "Lebanon",
    "Lesotho",
    "Liberia",
    "Libya",
    "Liechtenstein",
    "Lithuania",
    "Luxembourg",
    "Madagascar",
    "Malawi",
    "Malaysia",
    "Maldives",
    "Mali",
    "Malta",
    "Marshall Islands",
    "Mauritania",
    "Mauritius",
    "Mexico",
    "Micronesia",
    "Moldova",
    "Monaco",
    "Mongolia",
    "Montenegro",
    "Morocco",
    "Mozambique",
    "Myanmar",
    "Namibia",
    "Nauru",
    "Nepal",
    "Netherlands",
    "New Zealand",
    "Nicaragua",
    "Niger",
    "Nigeria",
    "North Korea",
    "North Macedonia",
    "Norway",
    "Oman",
    "Pakistan",
    "Palau",
    "Palestine",
    "Panama",
    "Papua New Guinea",
    "Paraguay",
    "Peru",
    "Philippines",
    "Poland",
    "Portugal",
    "Qatar",
    "Romania",
    "Russia",
    "Rwanda",
    "Saint Kitts and Nevis",
    "Saint Lucia",
    "Saint Vincent and the Grenadines",
    "Samoa",
    "San Marino",
    "São Tomé and Príncipe",
    "Saudi Arabia",
    "Senegal",
    "Serbia",
    "Seychelles",
    "Sierra Leone",
    "Singapore",
    "Slovakia",
    "Slovenia",
    "Solomon Islands",
    "Somalia",
    "South Africa",
    "South Korea",
    "South Sudan",
    "Spain",
    "Sri Lanka",
    "Sudan",
    "Suriname",
    "Sweden",
    "Switzerland",
    "Syria",
    "Taiwan",
    "Tajikistan",
    "Tanzania",
    "Thailand",
    "Timor-Leste",
    "Togo",
    "Tonga",
    "Trinidad and Tobago",
    "Tunisia",
    "Turkey",
    "Turkmenistan",
    "Tuvalu",
    "Uganda",
    "Ukraine",
    "United Arab Emirates",
    "United Kingdom",
    "United States",
    "Uruguay",
    "Uzbekistan",
    "Vanuatu",
    "Vatican City",
    "Venezuela",
    "Vietnam",
    "Yemen",
    "Zambia",
    "Zimbabwe",
    "Kosovo"
]


def get_db():
    conn = sqlite3.connect("players.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/players")
def players():
    q = request.args.get("search", "")
    page = request.args.get("page", 1, type=int)
    PER_PAGE = 50

    db = get_db()

    #Build base query
    params = []
    where_clause = ""
    if q:
        where_clause = """
            WHERE full_name LIKE ?
               OR nationality LIKE ?
               OR club LIKE ?
               OR positions LIKE ?
        """
        like = f"%{q}%"
        params.extend([like, like, like, like])

    #Get total count for x + y pages
    count_row = db.execute(
        f"SELECT COUNT(*) AS count FROM players {where_clause}", params).fetchone()
    total_players = count_row["count"] if count_row else 0

    # make pagination
    total_pages = (total_players // PER_PAGE) + (1 if total_players % PER_PAGE else 0)
    if total_pages == 0:
        total_pages = 1

    #make a maximum
    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    offset = (page - 1) * PER_PAGE


    players = db.execute(
        f"""
        SELECT * FROM players
        {where_clause}
        ORDER BY full_name
        LIMIT ? OFFSET ?
        """,
        (*params, PER_PAGE, offset)
    ).fetchall()

    db.close()

    return render_template(
        "players.html",
        players=players,
        search_query=q,
        page=page,
        total_pages=total_pages,
        total_players=total_players,
        per_page=PER_PAGE,
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        # basic checks
        if not username or not password:
            flash("Missing username or password!", "danger")
            return render_template("register.html")

        db = get_db()

        # check if username exists
        existing = db.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        if existing:
            db.close()
            flash("Username is already taken!", "danger")
            return render_template("register.html")

        # insert the new user
        db.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, generate_password_hash(password))
        )
        db.commit()
        db.close()

        flash("Account created successfully!", "success")
        return redirect(url_for("login"))


    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        db = get_db()
        user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        db.close()

        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("index"))

        flash("Invalid username or password", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/add", methods=["GET", "POST"])
def add_player():

    if "user_id" not in session:
        return redirect(url_for("login"))


    if request.method == "GET":
        return render_template("add.html", countries=COUNTRIES)


    full_name = request.form["full_name"].strip()
    birth_date = request.form["birth_date"]
    height_cm = request.form["height_cm"]
    positions = request.form["positions"].strip()
    nationality = request.form["nationality"].strip()
    age = request.form["age"]
    club = request.form["club"].strip()

    db = get_db()

    # duplicates check
    duplicate = db.execute("""
        SELECT id FROM players
        WHERE full_name = ? AND birth_date = ? AND club = ?
    """, (full_name, birth_date, club)).fetchone()

    if duplicate:
        db.close()
        flash("This player already exists!", "danger")
        return redirect(url_for("add_player"))


    db.execute("""
        INSERT INTO players (full_name, birth_date, height_cm, positions, nationality, age, club)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (full_name, birth_date, height_cm, positions, nationality, age, club))
    db.commit()
    db.close()

    flash("Player added successfully!", "success")
    return redirect(url_for("players"))




@app.route("/compare")
def compare():
    id1 = request.args.get("player_id")
    id2 = request.args.get("second")

    db = get_db()

    # compare the players
    player1 = None
    player2 = None

    if id1:
        player1 = db.execute("SELECT * FROM players WHERE id = ?", (id1,)).fetchone()

    if id2:
        player2 = db.execute("SELECT * FROM players WHERE id = ?", (id2,)).fetchone()

    #List for the players to comp.
    players = db.execute("SELECT id, full_name FROM players ORDER BY full_name").fetchall()

    db.close()

    return render_template("compare.html", player1=player1, player2=player2, players=players)

if __name__ == "__main__":
    app.run(debug=True)
