from fastapi import APIRouter, HTTPException, Path
from database import create_task, all_tasks, get_one_task, delete_task, update_task
from schema import Task, TaskPublic
from typing import Annotated

router = APIRouter(
    tags=["tasks"]
)


ValidObjectId = Annotated[str, Path(
    pattern="^[0-9a-fA-F]{24}$", description="Must be exactly 24 hexadecimal characters.", 
    example='507f1f77bcf86cd799439011')]


@router.get('/api/tasks/')
async def get_tasks() -> list[TaskPublic]:
    tasks = await all_tasks()
    return tasks


@router.post('/api/tasks/')
async def new_task(task: Task) -> TaskPublic:
    new_task = await create_task(task.model_dump())
    if new_task:
        print(new_task)
        return new_task
    raise HTTPException(500, 'Algo salio mal')
        

@router.get('/api/tasks/{id}')
async def get_task(id: ValidObjectId) -> TaskPublic:
    task = await get_one_task(id)
    if task:
        return task
    raise HTTPException(404, f'Task with id {id} not found.')


@router.put('/api/tasks/{id}')
async def put_task(id: ValidObjectId, task: Task) -> TaskPublic:
    new_task = await update_task(id, task.model_dump())
    if not new_task:
        raise HTTPException(404, f'Task with id {id} not found.')
    return new_task


@router.delete('/api/tasks/{id}')
async def remove_task(id: ValidObjectId) -> bool:
    task = await delete_task(id)
    if task:
        return task
    raise HTTPException(404, f'Task with id {id} not found.')
