from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Khoi chay server thanh cong!"}