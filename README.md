# FriendLoop

FriendLoop is a beginner-friendly social media application developed as a full-stack learning project. The frontend is built with **HTML5** and **CSS3**, while the backend core domain is implemented using **Python Object-Oriented Programming (OOP)**.

The project models the core features of a social media platform, including **users, posts, comments, likes, and followers**, providing a strong foundation for future development with **Django**.

---

# Live Demo

**Frontend Website:**
https://aleem-ghafoor.github.io/friendloop-html/

**GitHub Repository:**
https://github.com/Aleem-Ghafoor/friendloop-html

---

# Frontend Pages

* **auth.html** - Login page with a responsive authentication layout.
* **index.html** - Home feed displaying posts, profile summary, sidebar navigation, and quick actions.
* **explore.html** - Explore page featuring trending posts, hashtags, communities, and friend suggestions.
* **profile.html** - User profile page with profile information, statistics, bio, and personal posts.

---

# Frontend Features

* Responsive design for desktop, tablet, and mobile devices
* Semantic HTML structure
* Shared navigation and reusable layouts
* Accessible forms with descriptive labels
* Meaningful image `alt` text
* Responsive cards and post layouts
* Mobile-friendly navigation and content sections
* Separate CSS files for each page
* Lazy-loaded images

---

# Backend Features (Python OOP)

The backend currently runs entirely from the command line and models the core domain of the FriendLoop application.

## User Model

* User registration using class objects
* Password validation using properties
* Secure password encapsulation
* Follow and unfollow functionality
* Followers and following management
* Derived follower and following counts
* Object serialization using `to_dict()`
* Alternative object creation using `from_dict()`

## Post Model

* Create posts
* Content validation (maximum **280** characters)
* Like and unlike functionality
* Like count tracking
* Check whether a user has liked a post
* Comment management
* JSON serialization
* Human-readable string representation

## Comment Model

* Create comments
* Content validation (maximum **140** characters)
* Relationship with both **User** and **Post**
* JSON serialization
* Human-readable string representation

---

# Object Relationships

The project demonstrates real-world relationships between objects.

```text
User
├── follows ─────────► User
├── creates ─────────► Post
│
Post
├── belongs to ──────► User
├── contains ────────► Comment
└── liked by ────────► User
│
Comment
├── belongs to ──────► User
└── belongs to ──────► Post
```

---

# OOP Concepts Practiced

* Classes and Objects
* Constructors (`__init__`)
* Instance Variables
* Encapsulation
* Properties (`@property`)
* Getters and Setters
* Validation
* Instance Methods
* Class Methods
* Magic Methods (`__str__`, `__repr__`)
* Object Relationships
* Serialization (`to_dict()`)
* JSON File Handling
* Lists and Sets
* Exception Handling (`ValueError`)

---

# Technologies Used

## Frontend

* HTML5
* CSS3
* Responsive Media Queries

## Backend

* Python 3
* Object-Oriented Programming (OOP)
* JSON Module
* Datetime Module

## Tools

* Visual Studio Code
* Git
* GitHub

---

# Project Structure

```text
day-10/
│
├── auth.html
├── index.html
├── explore.html
├── profile.html
├── README.md
│
├── images/
│
├── template/
│   ├── auth.css
│   ├── header.css
│   ├── index.css
│   ├── explore.css
│   └── profile.css
│
└── models/
    ├── user.py
    ├── post.py
    ├── comment.py
    └── main.py
```

---

# Current Functionality

* Create multiple users
* Follow and unfollow users
* Create posts
* Like and unlike posts
* Add comments
* Display a social media feed
* Serialize users and posts into JSON files

---

# Future Improvements

* Django integration
* SQLite / PostgreSQL database
* User authentication
* Image uploads
* Search functionality
* Notifications
* REST API
* Admin dashboard
* Real-time chat
* Deployment

---

# Learning Goals

This project was built to strengthen both frontend and backend development skills by practicing:

* Responsive Web Design
* Semantic HTML
* CSS Layouts and Media Queries
* Python Object-Oriented Programming
* Object Relationships
* Data Validation
* JSON Serialization
* Software Design Principles
* Preparing domain models for future Django development
