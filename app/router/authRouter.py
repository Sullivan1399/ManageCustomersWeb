from fastapi import APIRouter, Depends, Form
from fastapi.responses import RedirectResponse, HTMLResponse

from app.database import Neo4JSingleton
from app.model.authModel import AuthModel

router = APIRouter()

def _get_neo4jClient():
    neo4jClient = Neo4JSingleton()
    return neo4jClient

@router.post("/")
async def LoginDatabase(auth: AuthModel):
    try:
        neo4jClient = _get_neo4jClient()
        neo4jClient.initialize_client(auth.uri, auth.database, auth.username, auth.password)
        return RedirectResponse(url="/customers/page", status_code=303)
    except Exception as e:
        return {"error": str(e)}
