from fastapi import FastAPI
app= FastAPI(title="my-first-docker")

@app.get("/")
def root():
    return {"message:":"Hello from inside a container!!!"}
#health api
@app.get("/health")
def health():
    return {"Status":"Healthy and happy"}
""""
DockerFile : A Dockerfile is a simple text file that acts like a recipe for packaging your app and everything it needs to run into a single container
"""