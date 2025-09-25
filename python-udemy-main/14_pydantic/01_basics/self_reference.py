from typing import List, Optional
from pydantic import BaseModel

class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List['Comment']] = None

Comment.model_rebuild()   # Python needs to know what refers to before it can validate the type


comment = Comment(
    id= 1,
    content="First comment",
    replies=[
        Comment(id=2, content="reply 1"),
        Comment(id=3, content="reply 2", replies=[
            Comment(id=4, content="nested reply")
        ])
    ]
)

# Comment 1: "First comment"
# ├── Comment 2: "reply 1"
# └── Comment 3: "reply 2"
#     └── Comment 4: "nested reply"