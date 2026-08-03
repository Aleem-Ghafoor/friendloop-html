
from datetime import datetime

class Comment:

    def __init__(self, id, author, post, content, created_at=datetime.now()):
        self.id = id
        self.author = author
        self.post = post
        self.content = content
        self.created_at = created_at

    def __str__(self):
        return f"\n@{self.author.username} : '{self.content}'" if len(self.content) <= 50 else f"\n'{self.content[:50]}...'"

    def to_dict(self):
        return {
            'id': self.id,
            'author_id': self.author.id,
            'post_id': self.post.id,
            'content': self.content,
            'created_at': self.created_at.isoformat(),
        }


    @property
    def content(self):
        return self._content
    
    @content.setter
    def content(self, value):
        if not value:
            raise ValueError("Content cannot be empty.")
        if len(value) > 140:
            raise ValueError("Content cannot exceed 140 characters.")
        
        self._content = value