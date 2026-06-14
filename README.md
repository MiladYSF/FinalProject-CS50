# PlayerBase

#### Description

PlayerBase is a web application for browsing, searching, and comparing football players from around the world. It was built as my final project for CS50, combining my lifelong passion for football with what I learned during the course.

The app lets you browse a global database of players, look up their details, compare two players side by side, and once logged in — contribute new players to the database.

## Features

- **Browse players** in a clean, card-based layout with pagination (50 players per page) for fast, responsive loading.
- **Search** the dataset to quickly find specific players.
- **Compare** any two players side by side in an attribute table.
- **Add players** (for registered users), with dropdowns for nationality and position to keep data consistent, plus a duplicate check based on full name, date of birth, and club.
- **User accounts** with secure registration and login (passwords are hashed before storage).

## Tech Stack

- **Flask** – routing and backend logic
- **SQL** – data storage
- **Jinja** – templating
- **Bootstrap** – styling

## Project Structure

**`app.py`** holds all the routes: homepage, players, add, compare, and authentication (login, register, logout). It handles password hashing and verification, queries the database for displaying, searching, comparing, and adding players, and renders templates with Jinja.

**`templates/`** contains all HTML files built on a shared `layout.html` base, which holds the navbar, Bootstrap imports, flash messages, and a Jinja content block. Every page extends this layout so the structure isn't repeated.

- `index.html` – homepage with a welcome message and project intro
- `players.html` – the player dataset displayed as Bootstrap cards (using auto-generated initial-based avatars instead of real images, for consistency across thousands of players)
- `add.html` – form for logged-in users to add new players
- `login.html` / `register.html` – user authentication

The player data comes from a CSV file containing thousands of real players worldwide, including full name, date of birth, height, position, nationality, age, and club.

## Design Notes

I chose auto-generated avatars with player initials rather than real photos, since many lesser-known players don't have images available — this keeps the design clean and consistent. I also deliberately left out edit and delete functions to avoid the risk of accidentally overwriting or removing data, preferring to handle corrections manually.
