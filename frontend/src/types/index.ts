export interface FeedbackItem {
  id: number;
  text: string;
  category: string;
  sentiment: string;
  status: string;
  created_at: string;
}

export interface FeedbackCreatePayload {
  text: string;
}

export interface FeedbackStatusUpdatePayload {
  status: string;
}
