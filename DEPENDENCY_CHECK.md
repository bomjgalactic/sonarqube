# OWASP Dependency-Check Integration Guide

## 1. Install the Plugin on SonarQube
Download `sonar-dependency-check-plugin` into `/opt/sonarqube/extensions/plugins` and restart the container:
- `docker exec -u 0 sonar-ce curl -L "https://github.com/dependency-check/dependency-check-sonar-plugin/releases/download/6.0.0/sonar-dependency-check-plugin-6.0.0.jar" -o /opt/sonarqube/extensions/plugins/sonar-dependency-check-plugin-6.0.0.jar`
- `docker exec -u 0 sonar-ce chown 1000:1000 /opt/sonarqube/extensions/plugins/sonar-dependency-check-plugin-6.0.0.jar`
- `docker restart sonar-ce`

## 2. Generate the Vulnerability Report
Scan `requirements.txt` using the official `owasp/dependency-check:latest` Docker image:
`docker run --rm -v "$(pwd)":/src:z -v "$(pwd)/odc-data":/usr/share/dependency-check/data:z -v "$(pwd)/reports":/report:z owasp/dependency-check:latest --nvdDatafeed "https://jeremylong.github.io/DependencyCheck/hb_nvd/" --enableExperimental --scan /src/requirements.txt --format "ALL" --project "Python-Practice-App" --out /report`

## 3. Configure `sonar-project.properties`
Specify report paths and exclude the `reports/` directory from source scanning:
- ``sonar.dependencyCheck.jsonReportPath=reports/dependency-check-report.json`
- `sonar.dependencyCheck.htmlReportPath=reports/dependency-check-report.html`
- `sonar.exclusions=**/__pycache__/*,**/venv/**,reports/**`

After running `sonar-scanner`, detected CVEs appear under the **Issues** tab (`Security` category). Updating vulnerable packages in `requirements.txt` and re-running the scan automatically resolves the findings.