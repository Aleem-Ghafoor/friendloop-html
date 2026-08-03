from datetime import datetime

class Post:

    def __init__(self, id, author, content, image_url=None, created_at=datetime.now()):
        self.id = id
        self.author = author
        self.content = content
        self.image_url = image_url
        self.created_at = created_at
        self._likes = set()
        self._comments = []


    def __str__(self):
        return f"\n'{self.content!r}'" if len(self.content) <= 50 else f"\n'{self.content[:50]!r}...'"
    
    def to_dict(self):
        return {
            'id': self.id,
            'author_id': self.author.id,
            'content': self.content,
            'image_url': self.image_url,
            'created_at': self.created_at.isoformat(),
            'like_count': self.like_count,
            'like': [user.id for user in self._likes],
            'comment_count': len(self._comments),
            'comments': [comment.to_dict() for comment in self._comments],
        }
        
        
    def add_comment(self, comment):
        self._comments.append(comment)

    def like(self, user):
        self._likes.add(user)

    def unlike(self, user):
        self._likes.discard(user)

    def is_liked_by(self, user):
        return user in self._likes

    @property
    def content(self):
        return self._content

    @content.setter
    def content(self, value):
        if not value:
            raise ValueError("Content cannot be empty.")
        if len(value) > 280:
            raise ValueError("Content cannot exceed 280 characters.")
        
        self._content = value

    @property
    def like_count(self):
        return len(self._likes)