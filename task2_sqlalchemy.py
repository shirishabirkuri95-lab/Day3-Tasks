from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    posts = relationship("Post", back_populates="author")

class Post(Base):
    __tablename__ = 'posts'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    user_id = Column(Integer, ForeignKey('users.id'))
    author = relationship("User", back_populates="posts")

engine = create_engine('sqlite:///day3.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

u = User(name="Shirisha")
session.add(u)
session.commit()
session.add(Post(title="My First Post", user_id=u.id))
session.commit()

user = session.query(User).first()
print(f"User: {user.name}, Posts: {[p.title for p in user.posts]}")
print("ORM + Migration Done!")
