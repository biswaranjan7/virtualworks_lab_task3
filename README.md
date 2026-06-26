# Coffee Rating Application

A dynamic web application built with Flask that allows users to view a selection of coffees and vote for their favorites. This project demonstrates backend data persistence using SQLite, API endpoint creation for voting logic, and a modern frontend built with vanilla HTML, CSS, and JavaScript.

## Features

- **Coffee Showcase:** Beautifully presents a curated list of coffees complete with titles, descriptions, and high-quality images.
- **Interactive Voting:** Users can cast their votes directly from the UI without reloading the page.
- **Real-Time UI Updates:** The frontend uses the Fetch API to submit votes and instantly updates the vote count displayed on the coffee card.
- **Persistent Storage:** All coffees and their respective vote counts are stored safely in a local SQLite database (`coffees.db`).
- **Premium Aesthetics:** Features a warm, modern, coffee-themed UI with clean typography and smooth micro-animations.

## Technology Stack

- **Backend:** Python 3, Flask framework.
- **Database:** SQLite.
- **Frontend:** HTML5, CSS3, and Vanilla JavaScript.

## Project Structure

```
task_3/
├── app.py                 # Core Flask application and SQLite initialization
├── requirements.txt       # Dependencies
├── coffees.db             # Auto-generated database file storing the coffee list and votes
├── static/
│   ├── app.js             # JavaScript logic to handle Fetch requests and DOM updates
│   └── style.css          # Styling for the application
└── templates/
    └── index.html         # Main HTML layout
```

## Setup and Installation

1. Ensure Python 3 is installed.
2. Navigate to the `task_3` directory in your terminal.
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. From the `task_3` directory, start the development server:
   ```bash
   python app.py
   ```
2. The server runs on port 5002 by default. Open your web browser and navigate to:
   [http://127.0.0.1:5002](http://127.0.0.1:5002)

## API Endpoints

- `GET /api/coffees` - Fetches the complete list of available coffees from the database, sorted by vote count and name.
- `POST /api/coffees/<id>/vote` - Increments the vote count for the specified coffee ID by 1 and returns the updated count.
