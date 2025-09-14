from fastapi import FastAPI

app = FastAPI()
request_count = 0

@app.get("/")
async def read_root():
    global request_count
    request_count += 1
    return {"message": "Hello World", "request_count": request_count}

@app.get("/stats")
async def get_stats():
    return {"total_requests": request_count}