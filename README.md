# Fastapi based blog writing web application

## Setup Guide
```bash
uv init fastapi_blog_application
uv sync
uv add "fastapi[standard]"
source .venv/bin/activate

# Launch an instance of the fastapi app on local server, dev mode included automatic server restarts on new changes
uv run fastapi dev main.py

#     server   Server started at http://127.0.0.1:8000
# server   Documentation at http://127.0.0.1:8000/docs

# server   Modern Documentation at http://127.0.0.1:8000/redoc
```