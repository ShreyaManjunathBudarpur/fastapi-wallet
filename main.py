# main.py
from fastapi import FastAPI
from routers.user_routes import router as user_router

# Create the FastAPI app
app = FastAPI(title="User Wallet API")

# Include user routes
app.include_router(user_router, prefix="/users")


# Optional: simple root endpoint for testing
@app.get("/")
def read_root():
    return {"message": "User Wallet API is running"}


# Only run this block when running `python main.py`
if __name__ == "__main__":
    import uvicorn
    # Pass the app object directly
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
