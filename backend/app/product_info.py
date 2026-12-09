"""Authenticated product binding and the fixed bundled handbook; no document HEAD as runtime."""
import json
import os
import re
from pathlib import Path
from fastapi import APIRouter
from starlette.responses import FileResponse
from app.graph import protected_bytes, GraphError
from app.errors import AccessError

router=APIRouter()
MANUAL=Path(__file__).parent/'resources'/'handbook.pdf'

@router.get('/api/product')
def product():
    source=None
    try:
        value=json.loads(protected_bytes(os.environ.get('GRAPH_ACCESS_BINDING_FILE','/run/importer/graph-access-binding.json')))
        candidate=value.get('source_commit')
        if isinstance(candidate,str) and re.fullmatch('[a-f0-9]{40}',candidate) and candidate==os.environ.get('OPERATIONS_SOURCE_COMMIT'):
            source=candidate
    except (OSError,ValueError,GraphError):pass
    return dict(source_commit=source,version=None,handbook_available=MANUAL.is_file(),handbook_url='/api/product/handbook')

@router.get('/api/product/handbook')
def handbook():
    if not MANUAL.is_file():raise AccessError(503,'Das Handbuch ist in diesem Stand nicht verfügbar. Bitte die Betreuung informieren.')
    return FileResponse(MANUAL,media_type='application/pdf',filename='Benutzerhandbuch.pdf',content_disposition_type='inline',
        headers={'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'})
