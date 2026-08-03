from datetime import datetime

class User:

    def __init__(self, id, username, email, _password, bio='', created_at=datetime.now()):
        self.id = id
        self.username = username
        self.email = email
        self._password = _password
        self.bio = bio
        self.created_at = created_at

        self._followers = set()
        self._following = set()

    def __repr__(self):
        return f"\nUser(id={self.id}, username='{self.username}')"
    
    def __str__(self):
        return f"\nUser: {self.username}"

    def follow(self, other_user):
        if self is other_user:
            raise ValueError("You cannot follow yourself.")
        
        self._following.add(other_user)
        other_user._followers.add(self)

    def unfollow(self, other_user):
        if self is other_user:
            raise ValueError("You cannot unfollow yourself.")
        
        self._following.discard(other_user)
        other_user._followers.discard(self)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'bio': self.bio,
            'created_at': self.created_at.isoformat(),
            'followers_count': self.followers_count,
            'following_count': self.following_count,
            'followers': [follower.id for follower in self._followers],
            'following': [user.id for user in self._following],
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data.get('id'),
            username=data.get('username'),
            email=data.get('email'),
            _password=data.get('_password'),
            bio=data.get('bio', ''),
            created_at=data.get('created_at', datetime.now())
        )

    @property
    def password(self):
        raise AttributeError("Password is write-only.")
    
    @password.setter
    def password(self, new_password):       
        if len(new_password) < 8 or not any(char.isdigit() for char in new_password):
            raise ValueError("Password must be at least 8 characters long and contain at least one number.")
        
        self._password = new_password

    @property
    def followers_count(self):
        return len(self._followers)

    @property
    def following_count(self):
        return len(self._following)