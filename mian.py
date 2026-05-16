from sqlalchemy.orm import joinedload

from database import engine, Base, SessionLocal

from models import (
    Author,
    Category,
    Tag,
    Post
)

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


session = SessionLocal()

try:

    author = Author(name="Abdulbosit")

    category = Category(name="Technology")

    tag1 = Tag(name="Python")
    tag2 = Tag(name="SQLAlchemy")

    session.add_all([
        author,
        category,
        tag1,
        tag2
    ])

    session.commit()

    # POSTS
    for i in range(5):

        post = Post(
            title=f"Post {i+1}",
            content="Some content",
            author_id=author.id,
            category_id=category.id
        )

        post.tags.append(tag1)
        post.tags.append(tag2)

        session.add(post)

    session.commit()

    print("\nSOLVED N+1 PROBLEM:\n")

    # joinedload SOLUTION
    posts = (
        session.query(Post)

        .options(
            joinedload(Post.author)
        )

        .all()
    )

    for post in posts:

        print(
            post.title,
            post.author.name
        )

except Exception as error:

    session.rollback()

    print(error)

finally:

    session.close()