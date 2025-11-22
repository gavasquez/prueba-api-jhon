from fastapi import APIRouter, HTTPException, status
from typing import List
from uuid import UUID
from ..models.post import Post
from ..database.db import posts_db

router = APIRouter(
    prefix="/posts",
    tags=["posts"],
    responses={404: {"description": "No encontrado"}},
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Post)
async def create_post(post: Post):
    posts_db.append(post)
    return post

@router.get("/", response_model=List[Post])
async def read_posts():
    return posts_db

@router.get("/{post_id}", response_model=Post)
async def read_post(post_id: UUID):
    for post in posts_db:
        if post.id == post_id:
            return post
    raise HTTPException(status_code=404, detail="Post no encontrado")

@router.put("/{post_id}", response_model=Post)
async def update_post(post_id: UUID, updated_post: Post):
    for i, post in enumerate(posts_db):
        if post.id == post_id:
            updated_post.id = post_id
            posts_db[i] = updated_post
            return updated_post
    raise HTTPException(status_code=404, detail="Post no encontrado")

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: UUID):
    for i, post in enumerate(posts_db):
        if post.id == post_id:
            del posts_db[i]
            return
    raise HTTPException(status_code=404, detail="Post no encontrado")
