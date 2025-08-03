from flask import Blueprint, request, jsonify
from app.models.conversation import Conversation, ConversationMessage
from app.db import db

conversation_bp = Blueprint('conversation', __name__)

@conversation_bp.route('/conversations', methods=['POST'])
def create_conversation():
    data = request.get_json()
    conv = Conversation(**data)
    db.session.add(conv)
    db.session.commit()
    return jsonify({'message': 'Conversation created', 'conversation_id': conv.id})

@conversation_bp.route('/conversations/<int:user_id>', methods=['GET'])
def get_conversations(user_id):
    conversations = Conversation.query.filter(
        (Conversation.user1_id == user_id) | (Conversation.user2_id == user_id)
    ).all()
    return jsonify([{
        'id': c.id,
        'item_id': c.item_id,
        'user1_id': c.user1_id,
        'user2_id': c.user2_id
    } for c in conversations])

@conversation_bp.route('/messages', methods=['POST'])
def send_message():
    data = request.get_json()
    msg = ConversationMessage(**data)
    db.session.add(msg)
    db.session.commit()
    return jsonify({'message': 'Message sent', 'message_id': msg.id})

@conversation_bp.route('/messages/<int:conversation_id>', methods=['GET'])
def get_messages(conversation_id):
    messages = ConversationMessage.query.filter_by(conversation_id=conversation_id).all()
    return jsonify([{
        'id': m.id,
        'content': m.content,
        'created_by': m.created_by,
        'created_at': m.created_at.isoformat()
    } for m in messages])

