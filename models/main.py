from comment import Comment
from post import Post
from user import User
import json

users = [
    User(1, "Alice", "alice@example.com", "12345678", "Hello, I'm Alice!"),
    User(2, "Bob", "bob@example.com", "12345678", "Hi everyone!"),
    User(3, "Charlie", "charlie@example.com", "12345678", "Hey, I'm Charlie!")
]

user1 = users[0]
user2 = users[1]
user3 = users[2]

user1.follow(user2)
user1.follow(user3)

print("User1 is following:", user1.following_count)
print("User2 has followers:", user2.followers_count)
print("User3 has followers:", user3.followers_count)

posts = [
    Post(1, user2, "This is my first post!", "https://example.com/image1.jpg"),
    Post(2, user2, "Hello world!", "https://example.com/image2.jpg")
]

post1 = posts[0]
post2 = posts[1]

post1.like(user1)
post1.like(user3)
post2.like(user1)

print("Post1 like count:", post1.like_count)
print("Post2 like count:", post2.like_count)

print("Is Post1 liked by User1?", post1.is_liked_by(user1))
print("Is Post2 liked by User3?", post2.is_liked_by(user3))
print("Is Post2 liked by User1?", post2.is_liked_by(user1))

comments = [
    Comment(1, user1, post1, "Great post!"),
    Comment(2, user3, post1, "Thanks for sharing!"),
    Comment(3, user3, post2, "Nice picture!"),
    Comment(4, user2, post2, "I appreciate your feedback!")
]

comment1 = comments[0]
comment2 = comments[1]
comment3 = comments[2]
comment4 = comments[3]

post1.add_comment(comment1)
post1.add_comment(comment2)
post2.add_comment(comment3)
post2.add_comment(comment4)

for post in posts:
    print("\n------------------------\n")
    print(f"Author: {post.author.username}\nPost: {post.content}\nLikes: {post.like_count}\nComments:")
    for comment in post._comments:
        print(f"{comment.author.username}: {comment.content}")

users_data = [user.to_dict() for user in users]
posts_data = [post.to_dict() for post in posts]

json.dump(users_data, open("users.json", "w"), indent=4)
json.dump(posts_data, open("posts.json", "w"), indent=4)