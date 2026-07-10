from fastapi import APIRouter

from app.schemas import RoutingResolveRequest, RoutingResolveResponse
from app.services.routing import RoutingService

router = APIRouter(prefix="/api/routing", tags=["routing"])
service = RoutingService()


@router.post("/resolve", response_model=RoutingResolveResponse)
def resolve_route(payload: RoutingResolveRequest) -> RoutingResolveResponse:
    return service.resolve(payload.text, payload.keypad_digit)
