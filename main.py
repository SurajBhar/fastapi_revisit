from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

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

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return f"<h1>{posts[0]['title']}</h1>"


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