from utils.json_handler import load_data, save_data, get_next_id
from datetime import datetime

class FeedbackModel:
    """Feedback model for student feedback management"""
    
    @staticmethod
    def create_feedback(user_id, rating, comments):
        """Create a new feedback"""
        feedbacks = load_data('feedback')
        
        new_feedback = {
            'id': get_next_id(feedbacks),
            'user_id': user_id,
            'rating': rating,
            'comments': comments,
            'date': datetime.now().strftime('%Y-%m-%d')
        }
        
        feedbacks.append(new_feedback)
        save_data('feedback', feedbacks)
        return new_feedback
    
    @staticmethod
    def find_by_id(feedback_id):
        """Find feedback by ID"""
        feedbacks = load_data('feedback')
        for feedback in feedbacks:
            if feedback['id'] == feedback_id:
                return feedback
        return None
    
    @staticmethod
    def find_by_user_id(user_id):
        """Find all feedback by user ID"""
        feedbacks = load_data('feedback')
        return [f for f in feedbacks if f['user_id'] == user_id]
    
    @staticmethod
    def get_all_feedback():
        """Get all feedback"""
        return load_data('feedback')
    
    @staticmethod
    def get_recent_feedback(limit=10):
        """Get recent feedback"""
        feedbacks = load_data('feedback')
        return feedbacks[-limit:] if len(feedbacks) > limit else feedbacks
    
    @staticmethod
    def get_average_rating():
        """Calculate average rating"""
        feedbacks = load_data('feedback')
        if not feedbacks:
            return 0
        total = sum(f['rating'] for f in feedbacks)
        return round(total / len(feedbacks), 2)
    
    @staticmethod
    def delete_feedback(feedback_id):
        """Delete feedback"""
        feedbacks = load_data('feedback')
        feedbacks = [f for f in feedbacks if f['id'] != feedback_id]
        save_data('feedback', feedbacks)
        return True