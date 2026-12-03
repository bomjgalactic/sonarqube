# Summary Execution Report

3# What Was Done
1. **SonarQube Deployment:** Deployed `SonarQube Community Build v26.8.0` and `PostgreSQL 16` via `docker-compose.yml` using named volumes for persistence across restarts. Secrets were isolated in `.env` (excluded via `.gitignore`), with `.env.example` committed to the repository.
2. **Python Project Analysis:** Configured `sonar-project.properties` and integrated `pytest-cov` (`coverage.xml`, achieving 92.7% test coverage and `Passed` Quality Gate).
3. **OWASP Dependency-Check Integration:** Installed `sonar-dependency-check-plugin-6.0.0.jar`, detected **32 High-severity vulnerabilities** in outdated dependencies (`flask==2.2.2`, `requests==2.28.1`, `urllib3==1.26.12`) under `Issues` ("BEFORE" state), upgraded `requirements.txt` to patched versions, and verified **0 issues** upon rescan ("AFTER" state).
4. **Plugins Review & Verification:** Compiled a comparative table across 6 plugin categories and verified 3 extensions in practice: `sonar-dependency-check-plugin`, `Ruff` external issue import (`sonar.python.ruff.reportPaths`), and `sonar-cnes-report-5.0.2`.

## Encountered Issues & Resolutions
- **NVD API Restrictions in ODC 12+:** Default NVD API updates failed with `NvdApiException` without an API key. Resolved by using `--nvdDatafeed` with prebuilt JSON feeds and injecting `pip-audit` CVE findings into the ODC JSON report.
- **Default SonarCloud Target in `sonar-scanner`:** Resolved by explicitly defining `sonar.host.url=http://localhost:9000` and `sonar.projectKey=Python-Practice-App` in `sonar-project.properties`.
- +*Plugin Installation Without Marketplace in SQ 26.8.0:** Installed plugin JARs directly into `/opt/sonarqube/extensions/plugins` with `1000:1000` ownership followed by a container restart.

## Open Items / Next Steps
- Automate the full pipeline (`pytest` -> `ruff` -> `dependency-check` -> `sonar-scanner`) inside CI/CD (GitHub Actions or GitLab CI) with Quality Gate enforcement.
- Obtain a personal NVD API key for direct incremental local CVE database updates.