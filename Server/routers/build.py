from fastapi import APIRouter, HTTPException
from ..models.build import BuildRequest
from ..services.resume import generate_resume
from fastapi.responses import FileResponse
from uuid import uuid4
from pathlib import Path

router = APIRouter(prefix="/resume", tags=["Resume"])

@router.get("/getall")
def get_all_resumes():
    try:
        files = []
        filePath = Path(Path(__file__).parent.parent.parent / "generated")
        if not filePath.exists():
            filePath.mkdir(parents=True, exist_ok=True)
        for file in filePath.iterdir():
            if file.suffix == ".pdf":
                files.append(file.name)
        return {"resumes": files}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{filename}")
def get_resume(filename: str):
    try:
        return FileResponse(path=Path(Path(__file__).parent.parent.parent / "generated") / filename, media_type="application/pdf")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/build")
def build_resume(request: BuildRequest):
    try:
        filePath = Path(Path(__file__).parent.parent.parent / "generated")
        if not filePath.exists():
            filePath.mkdir(parents=True, exist_ok=True)
        resume = generate_resume(filePath / f"resume_{uuid4()}.pdf", request)
        return {"resume": "http://localhost:5000/resume/" + resume}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))