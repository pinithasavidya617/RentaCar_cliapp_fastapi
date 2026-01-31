from fastapi import FastAPI
from rent_a_car.routers.car_router import router as car_router
from rent_a_car.routers.user_router import router as user_router
from rent_a_car.routers.booking_router import router as booking_router

from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

# Allow requests from your frontend
origins = [
    "http://127.0.0.1:5500",  # VS Code Live Server
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,      # allow your frontend origin
    allow_credentials=True,
    allow_methods=["*"],        # allow all HTTP methods (POST, GET, etc.)
    allow_headers=["*"],        # allow all headers
)


app.include_router(router=car_router)
app.include_router(router=user_router)
app.include_router(router=booking_router)
