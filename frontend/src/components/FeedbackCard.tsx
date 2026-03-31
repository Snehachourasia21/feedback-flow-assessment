import React from 'react';
import type { FeedbackItem } from '../types';
import { Badge } from './Badge';

interface Props {
  feedback: FeedbackItem;
  onStatusChange: (id: number, newStatus: string) => void;
}

export const FeedbackCard: React.FC<Props> = ({ feedback, onStatusChange }) => {
  const getSentimentType = (sentiment: string) => {
    switch (sentiment.toLowerCase()) {
      case 'positive': return 'positive';
      case 'negative': return 'negative';
      default: return 'neutral';
    }
  };

  const statusType = feedback.status.toLowerCase() === 'resolved' ? 'status-resolved' : 'status-new';

  return (
    <div className="feedback-item">
      <div className="feedback-header">
        <div className="badge-row">
          <Badge type="neutral">{feedback.category}</Badge>
          <Badge type={getSentimentType(feedback.sentiment)}>{feedback.sentiment}</Badge>
        </div>
        <Badge type={statusType}>{feedback.status}</Badge>
      </div>
      
      <p className="feedback-text">{feedback.text}</p>
      
      <div className="feedback-footer">
        <span>{new Date(feedback.created_at).toLocaleDateString()} at {new Date(feedback.created_at).toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</span>
        <div>
          <label style={{ marginRight: '0.5rem' }}>Status:</label>
          <select 
            className="status-select"
            value={feedback.status}
            onChange={(e) => onStatusChange(feedback.id, e.target.value)}
          >
            <option value="New">New</option>
            <option value="In Progress">In Progress</option>
            <option value="Resolved">Resolved</option>
          </select>
        </div>
      </div>
    </div>
  );
};
