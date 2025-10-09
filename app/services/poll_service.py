from fastapi import HTTPException
from app.schemas.poll import PollUpdate
from app.database import polls_db

def get_poll_by_id_service(poll_id : str):

    poll = polls_db.get(poll_id)

    if not poll:
        raise HTTPException(status_code=404, detail="404 not found")
    return poll

def delete_poll_service(poll_id:str, username:str):
    
    poll = get_poll_by_id_service(poll_id)

    if poll.owner != username:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to delete this poll"
        )
    
    del polls_db[poll_id]

    return {"message": "poll deleted successfully"}


def update_poll_service(poll_id:str, poll_update: PollUpdate, username:str):
    pass
