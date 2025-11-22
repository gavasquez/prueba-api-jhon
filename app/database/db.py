from typing import List
from ..models.post import Post

posts_db: List[Post] = [
    Post(
        title="Post 1",
        body="Body 1",
        userId=1
    )
]
