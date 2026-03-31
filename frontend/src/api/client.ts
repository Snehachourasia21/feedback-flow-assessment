import type { FeedbackItem, FeedbackCreatePayload, FeedbackStatusUpdatePayload } from '../types';

const API_URL = 'http://localhost:5000/api';

export const getFeedbacks = async (): Promise<FeedbackItem[]> => {
  const response = await fetch(`${API_URL}/feedback`);
  if (!response.ok) throw new Error('Failed to fetch');
  return response.json();
};

export const submitFeedback = async (payload: FeedbackCreatePayload): Promise<FeedbackItem> => {
  const response = await fetch(`${API_URL}/feedback`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  if (!response.ok) {
    const data = await response.json();
    throw new Error(data.error || 'Failed to submit');
  }
  return response.json();
};

export const updateFeedbackStatus = async (id: number, payload: FeedbackStatusUpdatePayload): Promise<FeedbackItem> => {
  const response = await fetch(`${API_URL}/feedback/${id}/status`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  if (!response.ok) throw new Error('Failed to update status');
  return response.json();
};
