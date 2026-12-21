from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "网页已经运行"}


@app.get("/health")
def health():
    return {"ok": True}
