from flask import Blueprint, request, jsonify
from app.database import get_db
from app.models import Feedback
from app.schemas import FeedbackCreate, FeedbackUpdateStatus, FeedbackResponse
from app.services import analyze_feedback
from pydantic import ValidationError
import structlog

logger = structlog.get_logger()
api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/feedback', methods=['POST'])
def submit_feedback():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON payload provided"}), 400
        
    try:
        # Interface Safety: Validate via Pydantic
        feedback_in = FeedbackCreate.model_validate(data)
    except ValidationError as e:
        logger.warning("invalid_payload", errors=e.errors())
        return jsonify({"error": "Validation failed", "details": e.errors()}), 422
        
    # Process using our service
    category, sentiment = analyze_feedback(feedback_in.text)
    
    # Store in database
    db_gen = get_db()
    db = next(db_gen)
    
    try:
        new_feedback = Feedback(
            text=feedback_in.text,
            category=category,
            sentiment=sentiment,
            status="New"
        )
        db.add(new_feedback)
        db.commit()
        db.refresh(new_feedback)
        
        # Format response
        response = FeedbackResponse.model_validate(new_feedback).model_dump()
        response["created_at"] = response["created_at"].isoformat()
        return jsonify(response), 201
    except Exception as e:
        db.rollback()
        logger.error("db_error", error=str(e))
        return jsonify({"error": "Internal server error"}), 500
    finally:
        db.close()

@api_bp.route('/feedback', methods=['GET'])
def get_feedbacks():
    db_gen = get_db()
    db = next(db_gen)
    try:
        feedbacks = db.query(Feedback).order_by(Feedback.created_at.desc()).all()
        results = []
        for f in feedbacks:
            resp = FeedbackResponse.model_validate(f).model_dump()
            resp["created_at"] = resp["created_at"].isoformat()
            results.append(resp)
        return jsonify(results), 200
    finally:
        db.close()

@api_bp.route('/feedback/<int:feedback_id>/status', methods=['PATCH'])
def update_status(feedback_id):
    data = request.get_json()
    try:
        status_update = FeedbackUpdateStatus.model_validate(data)
    except ValidationError as e:
        return jsonify({"details": e.errors()}), 422
        
    db_gen = get_db()
    db = next(db_gen)
    try:
        f = db.query(Feedback).filter(Feedback.id == feedback_id).first()
        if not f:
            return jsonify({"error": "Not found"}), 404
            
        f.status = status_update.status
        db.commit()
        db.refresh(f)
        
        resp = FeedbackResponse.model_validate(f).model_dump()
        resp["created_at"] = resp["created_at"].isoformat()
        return jsonify(resp), 200
    finally:
        db.close()
