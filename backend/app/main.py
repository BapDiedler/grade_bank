from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import auth, dossiers, documents
from app.models.cabinet import Cabinet
from app.models.user import User
from app.core.database import Base, engine

# Création des tables (à remplacer par Alembic en prod)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Premium Broker Backend",
    version="0.1.0"
)

# Routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(dossiers.router, prefix="/dossiers", tags=["dossiers"])
app.include_router(documents.router, prefix="/documents", tags=["documents"])

@app.get("/health")
def healthcheck():
    return {"status": "ok"}
