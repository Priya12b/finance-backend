from flask import Blueprint, request, jsonify
from models import db, Record
from utils.roles import role_required

record_bp = Blueprint('record', __name__)

# ✅ CREATE (Admin only)
@record_bp.route('/records', methods=['POST'])
@role_required(['admin'])
def create_record():
    data = request.json

    # ❌ Missing fields check
    required_fields = ['amount', 'type', 'category', 'date']

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    # ❌ Invalid type
    if data['type'] not in ['income', 'expense']:
        return jsonify({"error": "Type must be income or expense"}), 400

    # ❌ Invalid amount
    if data['amount'] <= 0:
        return jsonify({"error": "Amount must be positive"}), 400

    record = Record(**data)
    db.session.add(record)
    db.session.commit()

    return jsonify({"msg": "Record created"}), 201

# ✅ GET + FILTER
@record_bp.route('/records', methods=['GET'])
@role_required(['admin', 'analyst', 'viewer'])
def get_records():
    query = Record.query

    # 🔍 Filters
    type_filter = request.args.get('type')
    category = request.args.get('category')
    date = request.args.get('date')

    if type_filter:
        query = query.filter_by(type=type_filter)

    if category:
        query = query.filter_by(category=category)

    if date:
        query = query.filter_by(date=date)

    records = query.all()

    return jsonify([
        {
            "id": r.id,
            "amount": r.amount,
            "type": r.type,
            "category": r.category,
            "date": r.date,
            "note": r.note
        } for r in records
    ])


# ✏️ UPDATE (Admin only)
@record_bp.route('/records/<int:id>', methods=['PUT'])
@role_required(['admin'])
def update_record(id):
    data = request.json
    record = Record.query.get(id)

    if not record:
        return jsonify({"msg": "Record not found"}), 404
    
    if 'amount' in data and data['amount'] <= 0:
        return jsonify({"error": "Amount must be positive"}), 400

    if 'type' in data and data['type'] not in ['income', 'expense']:
        return jsonify({"error": "Invalid type"}), 400

    record.amount = data.get('amount', record.amount)
    record.type = data.get('type', record.type)
    record.category = data.get('category', record.category)
    record.date = data.get('date', record.date)
    record.note = data.get('note', record.note)

    db.session.commit()

    return jsonify({"msg": "Record updated"})


# ❌ DELETE (Admin only)
@record_bp.route('/records/<int:id>', methods=['DELETE'])
@role_required(['admin'])
def delete_record(id):
    record = Record.query.get(id)

    if not record:
        return jsonify({"msg": "Record not found"}), 404

    db.session.delete(record)
    db.session.commit()

    return jsonify({"msg": "Record deleted"})