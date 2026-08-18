from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from database import Base, engine

from routers.medical_router import router as medical_router
from routers.prescription_router import router as prescription_router

Base.metadata.create_all(bind=engine)


app = FastAPI(title="MedCare E-Prescription", version="1.0.0")


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "message": str(exc.detail),
            "data": None,
            "error": exc.detail,
            "path": request.url.path,
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):

    return JSONResponse(
        status_code=422,
        content={
            "statusCode": 422,
            "message": "Dữ liệu không hợp lệ",
            "data": exc.errors(),
            "error": "Validation Error",
            "path": request.url.path,
        },
    )


app.include_router(medical_router)

app.include_router(prescription_router)
