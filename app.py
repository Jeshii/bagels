from flask import Flask, render_template
import os
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = 'sqlite:///bagels.db'
engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})
Session = sessionmaker(bind=engine)
Base = declarative_base()


class Bagel(Base):
    __tablename__ = 'bagels'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    ingredients = Column(Text)
    instructions = Column(Text)


def init_db(seed=True, force=False):
    if force and os.path.exists('bagels.db'):
        os.remove('bagels.db')
    Base.metadata.create_all(engine)
    session = Session()
    if seed and not session.query(Bagel).first():
        sample = [
            Bagel(
                name='Plain',
                description='Classic plain bagel.',
                ingredients='High-gluten flour\nWater\nYeast\nSalt\nSugar',
                instructions='1. Mix ingredients.\n2. Knead for 10 minutes.\n3. Let rise.\n4. Shape, boil, and bake.'
            ),
            Bagel(
                name='Everything',
                description='Sesame, poppy, onion, garlic, salt.',
                ingredients='High-gluten flour\nWater\nYeast\nSalt\nEverything seasoning',
                instructions='1. Make dough.\n2. Top with everything seasoning before baking.'
            ),
            Bagel(
                name='Cinnamon Raisin',
                description='Sweet with cinnamon and raisins.',
                ingredients='Flour\nWater\nYeast\nSalt\nSugar\nCinnamon\nRaisins',
                instructions='1. Add cinnamon and raisins to dough.\n2. Proceed with standard bagel method.'
            )
        ]
        session.add_all(sample)
        session.commit()
    session.close()


def index():
    session = Session()
    bagels = session.query(Bagel).all()
    session.close()
    return render_template('index.html', bagels=bagels)


def create_app(config=None):
    app = Flask(__name__, template_folder='templates', static_folder='static')
    if config:
        app.config.update(config)

    # register simple route
    app.add_url_rule('/', 'index', index)

    return app


# Note: use `create_app()` as the application factory.
