# EtNós · Software Project (UFF)

Course project for **Software Project** at Universidade Federal Fluminense (UFF), 2026.1.

EtNós is a digital, adapted version of the board game *Ethnos*, for 4 to 6 players. Each player recruits tribe cards and plays them in bands to take control of kingdoms on the map. After three eras, the player with the most glory points wins.

The project goes from requirements and object-oriented modeling to the implementation.

## Highlights

- Game rules written as functional requirements ([docs/requisitos.md](docs/requisitos.md))
- Domain model in classes ([docs/classes.md](docs/classes.md)), with class, sequence and communication diagrams shown inside the app (Mermaid)
- Game state and rules live in the backend; the web client only renders them

## Tech stack

| Part | Technology |
|---|---|
| Backend | Python · FastAPI · Pydantic |
| Domain model | TypeScript classes (`backend/ts`) |
| Frontend | Next.js · React · TypeScript · Zustand · Framer Motion · Mermaid |

## Project structure

```text
backend/python/   FastAPI app: match state, rules, diagram routes
backend/ts/       domain classes (player, card, band, kingdom, tribe...) and diagrams
frontend/         Next.js app: game, diagrams and team pages
docs/             requirements, classes and frontend notes
```

## Running locally

```bash
cd frontend
npm install
npm run dev
```

Then open [http://localhost:3000](http://localhost:3000). The frontend expects the API at `http://localhost:8000` (`NEXT_PUBLIC_API_URL`); see [docs/frontend.md](docs/frontend.md) for running the backend.

## Status

Work in progress: the four tribes still use placeholder names and their specific abilities are not implemented yet.
