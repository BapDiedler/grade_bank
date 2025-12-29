from fastapi import APIRouter, Depends
from app.models.dossier import Dossier
from app.dependencies import get_db, get_current_user

router = APIRouter()

@router.post("/")
def create_dossier(data: dict, db=Depends(get_db), user=Depends(get_current_user)):
    dossier = Dossier(
        cabinet_id=user["cabinet_id"],
        client_id=data["client_id"],
        type=data["type"],
        status="draft"
    )
    db.add(dossier)
    db.commit()
    return dossier
