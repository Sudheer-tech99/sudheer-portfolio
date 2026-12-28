# Sudheer Portfolio — Local setup

## Open in VS Code

1. Open this folder in VS Code.
2. Open **Terminal → New Terminal**. The terminal should start in this folder.
3. Run these commands in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
$env:DEBUG = "True"
$env:TERM_PROGRAM = "vscode"
python manage.py runserver 127.0.0.1:8100
```

Keep the terminal open while you view the site. Open <http://127.0.0.1:8100/> or <http://127.0.0.1:8100/home/> in Chrome. The root address redirects to the portfolio homepage.

## If Chrome says the site cannot be reached

With the server still running, open a second VS Code terminal and run:

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8100/home/
```

A `StatusCode : 200` means Django is reachable. If the request errors, check that the first terminal still shows the server running and that Windows has not blocked Python. When Chrome opens the page, the first terminal should log `GET /home/`.

## Updating packages later

Run `python -m pip install -r requirements.txt` from the project folder.

## Adding project images

For images that should appear on the deployed site, add the files under `static/Images/Project/` and enter their paths relative to `static/` in the project's **Static cover path** field or a gallery image's **Static path** field in Django admin. For example: `Images/Project/my-project.png`. Include the image files in the GitHub update so the deployment's static-file collection can serve them.
