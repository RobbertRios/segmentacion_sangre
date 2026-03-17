from fastapi import FastAPI
from app.routers.segmentacion import router as segmentacion_router

app = FastAPI(
    title="Microservicio Segmentación Sangre",
    description="Segmentación de imágenes de sangre para análisis de micronúcleos",
    version="1.0.0"
)

app.include_router(segmentacion_router)
