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

## Jinja 2 Templates
- template let us write proper html files and pass in our dynamic data.
- api post returns JSON which is not what humans would like to read on browser, so we need HTML templates for generating beautiful web pages.
- Jinja 2 is already included if you install "fastapi[standard]"
- Jinja 2 is the templating engine that fastapi uses, it's also used by flask.
- Other way to install jinja 2: `pip install jinja2` or `uv add jinja2`
- Bootstrap for Styling.
