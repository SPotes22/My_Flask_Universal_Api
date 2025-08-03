from flask import Blueprint, request, jsonify
from app.models.transaction import Transaction
from app.db import db

transaction_bp = Blueprint('transaction', __name__)
'''
@transaction_bp.route('/transactions', methods=['POST'])
def create_transaction():
    data = request.get_json()
    transaction = Transaction(**data)
    db.session.add(transaction)
    db.session.commit()
    return jsonify({'message': 'Transaction created', 'transaction_id': transaction.id})

@transaction_bp.route('/transactions', methods=['GET'])
def get_transactions():
    transactions = Transaction.query.all()
    return jsonify([{
        'id': t.id,
        'user_id': t.user_id,
        'item_id': t.item_id,
        'amount': t.amount,
        'status': t.status,
        'created_at': t.created_at.isoformat()
    } for t in transactions])

@transaction_bp.route('/transactions/<int:id>', methods=['GET'])
def get_transaction(id):
    t = Transaction.query.get_or_404(id)
    return jsonify({
        'id': t.id,
        'user_id': t.user_id,
        'item_id': t.item_id,
        'amount': t.amount,
        'status': t.status,
        'created_at': t.created_at.isoformat()
    })

@transaction_bp.route('/transactions/<int:id>', methods=['PUT'])
def update_transaction(id):
    t = Transaction.query.get_or_404(id)
    data = request.get_json()
    for key in data:
        setattr(t, key, data[key])
    db.session.commit()
    return jsonify({'message': 'Transaction updated'})

@transaction_bp.route('/transactions/<int:id>', methods=['DELETE'])
def delete_transaction(id):
    t = Transaction.query.get_or_404(id)
    db.session.delete(t)
    db.session.commit()
    return jsonify({'message': 'Transaction deleted'})
'''

transaction_bp = Blueprint('transaction', __name__)

@transaction_bp.route('/transaccion', methods=['POST'])
def create_transaction():
    data = request.get_json()
    transaction = Transaction(**data)
    db.session.add(transaction)
    db.session.commit()
    return jsonify({'message': 'Transacción registrada', 'transaction_id': transaction.transaction_id}), 200

@transaction_bp.route('/transaccion', methods=['GET'])
def get_transactions():
    transactions = Transaction.query.all()
    return jsonify([{
        'id': t.id,
        'transaction_id': t.transaction_id,
        'monto': t.monto,
        'titular': t.titular,
        'ultimos_4_digitos': t.ultimos_4_digitos,
        'marca_tarjeta': t.marca_tarjeta,
        'direccion': t.direccion,
        'ciudad': t.ciudad,
        'departamento': t.departamento,
        'codigo_postal': t.codigo_postal,
        'fecha': t.fecha.isoformat()
    } for t in transactions])



