from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_db():
    from app.models.users import User
    from app.models.item import Item
    from app.models.conversation import Conversation, ConversationMessage
    from app.models.transaction import Transaction
    db.create_all()

