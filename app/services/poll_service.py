from fastapi import HTTPException
from app.schemas.poll import PollUpdate
from app.database import polls_db, votes_db

def get_poll_by_id_service(poll_id : str):

    poll = polls_db.get(poll_id)

    if not poll:
        raise HTTPException(status_code=404, detail="404 not found")
    return poll

def delete_poll_service(poll_id:str, username:str):
    
    poll = get_poll_by_id_service(poll_id)

    if poll['owner'] != username:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to delete this poll"
        )
    
    del polls_db[poll_id]

    return {"message": "poll deleted successfully"}


def update_poll_service(poll_id:str, poll_update: PollUpdate, username:str):
    poll = get_poll_by_id_service(poll_id)

    if poll['owner'] != username:
        raise HTTPException(
            status_code=403,
            detail="Not authorized to update this poll"
        )
    
    poll['question'] = poll_update.question

    polls_db[poll_id] = poll

    return poll


def vote_on_poll_service(poll_id: str, option_id: int, username: str):
    
    poll = get_poll_by_id_service(poll_id)

    if poll_id in votes_db and username in votes_db[poll_id]:

        raise HTTPException(
            status_code=400,
            detail="User has already voted on this poll"
        )
    
    
    option_found = False
    for option in poll['options']:
        if option['id'] == option_id:
            option_found = True
            option['votes'] += 1
            break
    
    if not option_found:
        raise HTTPException(
            status_code=404,
            detail="Option not found"
        )
    
    if poll_id not in votes_db:
        votes_db[poll_id] = set()
    votes_db[poll_id].add(username)
    
    polls_db[poll_id] = poll
    
    return poll
