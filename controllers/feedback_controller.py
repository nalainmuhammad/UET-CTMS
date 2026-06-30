from utils.json_handler import load_data, save_data, get_next_id
from datetime import datetime

class FeedbackController:
    """Feedback controller"""
    
    def get_all_feedback(self):
        """Get all feedback"""
        return load_data('feedback')
    
    def add_feedback(self, user_id, rating, comments):
        """Add new feedback"""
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
        
        return True, 'Feedback submitted successfully!'