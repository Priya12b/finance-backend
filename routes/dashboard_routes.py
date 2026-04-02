from flask import Blueprint, jsonify
from models import Record
from utils.roles import role_required
from collections import defaultdict

dashboard_bp = Blueprint('dashboard', __name__)


# ✅ BASIC SUMMARY
@dashboard_bp.route('/dashboard/summary', methods=['GET'])
@role_required(['admin', 'analyst'])
def get_summary():
    records = Record.query.all()

    income = sum(r.amount for r in records if r.type == "income")
    expense = sum(r.amount for r in records if r.type == "expense")

    return jsonify({
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    })


# ✅ CATEGORY-WISE TOTALS
@dashboard_bp.route('/dashboard/category', methods=['GET'])
@role_required(['admin', 'analyst'])
def category_totals():
    records = Record.query.all()

    category_data = defaultdict(float)

    for r in records:
        category_data[r.category] += r.amount

    return jsonify(category_data)


# ✅ MONTHLY TRENDS
# @dashboard_bp.route('/dashboard/monthly', methods=['GET'])
# @role_required(['admin', 'analyst'])
# def monthly_trends():
#     records = Record.query.all()

#     monthly_data = defaultdict(float)

#     for r in records:
#         month = r.date[:7]  # "YYYY-MM"
#         monthly_data[month] += r.amount

#     return jsonify(monthly_data)
@dashboard_bp.route('/dashboard/monthly', methods=['GET'])
@role_required(['admin', 'analyst'])
def monthly_trends():
    records = Record.query.all()

    monthly_data = {}

    for r in records:
        month = r.date[:7]  # YYYY-MM

        if month not in monthly_data:
            monthly_data[month] = {"income": 0, "expense": 0}

        if r.type == "income":
            monthly_data[month]["income"] += r.amount
        else:
            monthly_data[month]["expense"] += r.amount

    return jsonify(monthly_data)

# ✅ RECENT ACTIVITY
@dashboard_bp.route('/dashboard/recent', methods=['GET'])
@role_required(['admin', 'analyst'])
def recent_activity():
    records = Record.query.order_by(Record.id.desc()).limit(5).all()

    return jsonify([
        {
            "amount": r.amount,
            "type": r.type,
            "category": r.category,
            "date": r.date
        } for r in records
    ])