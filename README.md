# backend-cloud – Digi Vincent Backend server 2

EE 471 Mini Project 4. Django server running in a Docker container on an Azure Linux VM.
The Flutter app sends its AI-generated image here (multipart field `image`).

| Method | URL | Response |
|---|---|---|
| GET | `/` | `{"service": "backend-cloud", "version": "X.Y.Z"}` |
| POST | `/get/resolution` | `{"width", "height", "resolution": "512x512", "format", "mode"}` |
| POST | `/convert/grayscale` | grayscale PNG image |

## CI/CD

- **CI Linting** (`ci_linting.yaml`): ruff check + ruff format + pre-commit on every PR to `main`.
- **CI Semantic Versioning** (`ci_version.yaml`): semantic-release on every push to `main`.
  Conventional commits decide the version (`fix:` → patch, `feat:` → minor), and `VERSION`,
  `CHANGELOG.md`, the git tag and the GitHub release are updated.
- **CD Azure VM** (`cd_azure.yaml`): runs after versioning succeeds; connects to the VM over SSH,
  pulls `main`, builds `backend-cloud:<version>` and restarts the container on port 8000.

Repository secrets: `VM_HOST` (VM public IP), `VM_USER` (`azureuser`), `VM_SSH_KEY` (private key).

## Run locally

```bash
pip install -r requirements.txt
python manage.py test
python manage.py runserver 0.0.0.0:8000
```

Logs on the VM: `docker logs -f backend-cloud`
