from fastapi import FastAPI
import docker

app = FastAPI(title="Docker Manager API")
client = docker.from_env()

# 1. Health Check Endpoint
@app.get("/api/health")
def health_check():
    return {"status": "ok", "message": "Backend is running smoothly"}

# 2. Docker Images List Endpoint
@app.get("/api/images")
def get_images():
    images = client.images.list()
    # Image விவரங்களை அழகா JSON Format-க்கு மாற்றுறோம்
    return [
        {
            "id": img.short_id,
            "tags": img.tags,
            "size_mb": round(img.attrs['Size'] / (1024 * 1024), 2)
        } for img in images
    ]
