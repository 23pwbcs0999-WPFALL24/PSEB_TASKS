from fastapi import FastAPI
app= FastAPI(title="my-first-docker")

@app.get("/")
def root():
    return {"message:":"Hello from inside a container!!!"}

@app.get("/health")
def health():
    return {"Status":"Healthy and happy"}
