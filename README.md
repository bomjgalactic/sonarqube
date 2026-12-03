# SonarQube + Python App (DevSecOps Practice)

Local deployment of **SonarQube Community Build (v26.8.0)** with **PostgreSQL 16** via Docker Compose, integrating unit test coverage (`Pytest-cov`), `Ruff` linter reporting, and dependency vulnerability scanning (`OWASP Dependency-Check`).

## Repository Structure
- `docker-compose.yml` — `sonarqube` and `db` (PostgreSQL) services with named volumes for data persistence.
- `.env.example` — environment variables template (no real passwords or tokens).
- `DEPENDENCY_CHECK.md` — guide for integrating OWASP Dependency-Check.
- `PLUGINS.md` — review and comparison table of SonarQube Community Build plugins.
- `REPORT.md` — summary report of completed tasks, resolved issues, and open items.
- `python-app/` — sample Python application (`src/`, `tests/`, `requirements.txt`, `sonar-project.properties`).

## 1. Host Preparation & SonarQube Startup
1. Copy the environment template and set secure credentials:
	`cp .env.example .env`
2. Configure `vm.max_map_count` required by Elasticsearch inside SonarQube:
	`sudo sysctl -w vm.max_map_count=524288`
3. Start the stack in detached mode:
	`docker compose up -d`
4. Open `http://localhost:9000` (`admin` / `admin`) and update the default administrator password.

## 2. Python Project Setup & First Analysis
1. Navigate to `python-app`, create a virtual environment, and install dependencies:
	`python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`
2. Generate unit test coverage and linter reports:
	`pytest --cov=src --cov-report=xml:coverage.xml`
	`ruff check src/ --output-format=json > reports/ruff-report.json || true`
3. Run the scanner (pass the token via CLI without committing it to Git):
	`sonar-scanner -Dsonar.token=<YOUR_TOKEN>`