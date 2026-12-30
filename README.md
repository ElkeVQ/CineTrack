# CineTrack

CineTrack is a command-line application written in Python that lets users manage films and series.

## Features

- Add films and series
- View films and series
- Search by title
- Change the watch status
- Add ratings
- Track episodes
- View statistics
- Export CSV reports

## Technologies

- Python
- SQLite
- Git
- GitHub

## Project structure

```
CineTrack/
├── data_layer/          # Database connection and repositories
├── domain_layer/        # Media and episode classes
├── service_layer/       # Application logic
├── ui_layer/            # Command-line interface
├── main.py              # Entry point
├── .env.example         # Example settings file
└── requirements.txt     # Python packages
```

## Installation

Python 3 must be installed. The commands below are for the Windows Command Prompt.

1. Clone the repository and open the project folder:

   ```
   git clone https://github.com/ElkeVQ/CineTrack.git
   cd CineTrack
   ```

2. Create and activate a virtual environment:

   ```
   py -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the requirements:

   ```
   python -m pip install -r requirements.txt
   ```

4. Create the settings file:

   ```
   copy .env.example .env
   ```

5. Start the application:

   ```
   python main.py
   ```

## Configuration

## Configuration

The application reads its settings from a `.env` file, which is not included in the repository. Copy `.env.example` to `.env` and set `DATABASE_PATH` to the location of your database.

## Database

CineTrack uses an SQLite database with two tables:

1. `media`
2. `episodes`

The database is created automatically at `data/cinetrack.db` when it does not exist yet.

### Using the sample database

A sample database is provided separately with the assignment. Create a folder named `data` in the project folder and copy `cinetrack.db` into it. The `.env` file must contain `DATABASE_PATH=data/cinetrack.db`.