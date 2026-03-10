# from typing import TypedDict
from pymongo import AsyncMongoClient
from bson import ObjectId
from schema import TaskPublic
# from pymongo.asynchronous.collection import Collection


# class Task(TypedDict):
#     name: str
#     completed: bool



uri = "mongodb://localhost:27017"
client = AsyncMongoClient(uri)

database = client["tasks_database"]
collection = database["tasks_collection"]


async def get_one_task(id: str):
    task = await collection.find_one({"_id": ObjectId(id)})
    return task


async def all_tasks():
    tasks = []
    cursor = collection.find()
    async for document in cursor:
        tasks.append(TaskPublic(**document))
    return tasks


async def create_task(task):
    print('antes de...')
    new_task = await collection.insert_one(task)
    print('despues de...')
    created_task = await collection.find_one({"_id": new_task.inserted_id})
    return created_task


async def update_task(id: str, task: dict):
    task_id = ObjectId(id)
    await collection.update_one({"_id": task_id}, {'$set': task})
    document = await collection.find_one({"_id": task_id})
    return document


async def delete_task(id: str):
    """
    Delete a task by its ID.

    Returns:
        bool: True if the task was deleted, False if the task was not found.
    """
    task = await collection.delete_one({"_id": ObjectId(id)})
    return task.deleted_count > 0
