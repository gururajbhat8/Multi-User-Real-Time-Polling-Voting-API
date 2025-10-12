from fastapi import HTTPException, status, APIRouter, Depends, WebSocket, WebSocketDisconnect
from app.services.poll_service import (
    create_poll_service,
    get_poll_by_id_service,
    delete_poll_service,
    update_poll_service,
    vote_on_poll_service,
)
from app.schemas.poll import PollCreate, PollUpdate, Poll
from app.security import get_current_user
from app.websocket import manager

router = APIRouter()

@router.post("/", response_model=Poll, status_code=status.HTTP_201_CREATED)
def create_poll(poll: PollCreate, current_user=Depends(get_current_user)):
    return create_poll_service(poll_data=poll, username=current_user.username)

@router.get("/{poll_id}", response_model=Poll)
def get_poll(poll_id: str):

    poll = get_poll_by_id_service(poll_id)
    return poll

@router.delete("/{poll_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_poll(poll_id : str, current_user=Depends(get_current_user)):

    delete_poll_service(poll_id, current_user.username)


@router.put("/{poll_id}", response_model=Poll)
def update_poll(poll_id: str, poll_update: PollUpdate, current_user = Depends(get_current_user)):
    
    updated_poll = update_poll_service(poll_id, poll_update, current_user.username)

    return updated_poll


@router.post("/{poll_id}/vote", response_model=Poll)
async def vote_on_poll(poll_id: str, option_id: int, current_user = Depends(get_current_user)):
    
    updated_poll = await vote_on_poll_service(poll_id, option_id, current_user.username)
    return updated_poll

@router.websocket("/ws/{poll_id}")
async def websocket_endpoint(websocket:WebSocket, poll_id: str):
    await manager.connect(websocket)

    try:
        while True:
            await websocket.receive_text()
    
    finally:
        manager.disconnect(websocket)
