from fastapi import APIRouter, HTTPException, status
from app.schemas import HorseCreate,HorseRead,HorseUpdate

router=APIRouter(prefix="/horses",tags=["horses"])

horses:dict[int,HorseRead]={}
next_id=1

def get_or_404(horse_id:int)->HorseRead:
    if horse_id not in horses:
        raise HTTPException(status.HTTP_404_NOT_FOUND,f"Horse {horse_id} not found")
    return horses[horse_id]

@router.get("")
def list_horses()->list[HorseRead]:
    return list(horses.values())

@router.get("/{horse_id}")
def get_horse(horse_id:int)->HorseRead:
    return get_or_404(horse_id)

@router.post("",status_code=status.HTTP_201_CREATED)
def create_horse(payload: HorseCreate)->HorseRead:
    global next_id

    horse=HorseRead(id=next_id,**payload.model_dump())
    horses[horse.id]=horse
    next_id+=1

    return horse

@router.patch("/{horse_id}")
def update_horse(horse_id:int,payload:HorseUpdate)-> HorseRead:
    horse=get_or_404(horse_id)

    changes=payload.model_dump(exclude_unset=True)
    updated=horse.model_copy(update=changes)
    horses[horse_id]=updated

    return updated

@router.put("/{horse_id}")
def replace_horse(horse_id:int,payload:HorseCreate)->HorseRead:
    get_or_404(horse_id)

    replaced=HorseRead(id=horse_id,**payload.model_dump())
    horses[horse_id]=replaced

    return replaced

@router.delete("/{horse_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_horse(horse_id:int)->None:
    get_or_404(horse_id)
    del horses[horse_id]

    
