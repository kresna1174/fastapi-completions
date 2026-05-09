from fastapi import APIRouter
from http import HTTPStatus

from app.schema import CompletionRequest, CompletionResponse
from app.services import generate_response

router = APIRouter()

@router.post("/completions", response_model=CompletionResponse, status_code=HTTPStatus.OK)
def completions(body: CompletionRequest) -> CompletionResponse:
    response = generate_response(body.message, body.lang)
    return CompletionResponse(data=response)