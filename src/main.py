from fastapi import FastAPI, Depends, HTTPException, status
from src import models, routes
from src.database import engine, SessionLocal
from fastapi.middleware.cors import CORSMiddleware

# Initialize the database
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title='FastAPI Task Manager')

# Include routes
app.include_router(routes.router)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Run server (if needed)
#if __name__ == "__main__":
#    import uvicorn
#    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
