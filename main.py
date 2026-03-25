from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
# We can use Jinja2 templates to render HTML pages.
# from fastapi.responses import HTMLResponse

app = FastAPI()
# We need to instruct the application to look for templates in the "templates" directory.
templates = Jinja2Templates(directory="templates")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Suraj Bhardwaj",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "March 25, 2026",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": "March 26, 2026",
    },
]

'''
We should keep the api routes and html routes seperate.
This is because the api routes will be used by the frontend to fetch data, 
while the html routes will be used to render the frontend.
'''

@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title": "Home"})


@app.get("/api/posts")
def get_posts():
    '''
    Get all posts:
        Fatsapi will automatically convert the 
        list of dictionaries to JSON and 
        set the appropriate content type 
        in the response header.
    '''
    return posts