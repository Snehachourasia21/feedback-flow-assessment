import React, { useEffect, useState } from 'react';
import { getFeedbacks, submitFeedback, updateFeedbackStatus } from './api/client';
import type { FeedbackItem } from './types';
import { FeedbackCard } from './components/FeedbackCard';
import './App.css';

function App() {
  const [feedbacks, setFeedbacks] = useState<FeedbackItem[]>([]);
  const [text, setText] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const fetchFeedbacks = async () => {
    try {
      const data = await getFeedbacks();
      setFeedbacks(data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    fetchFeedbacks();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (text.length < 10) {
      setError('Feedback must be at least 10 characters long.');
      return;
    }
    setError('');
    setIsLoading(true);
    try {
      await submitFeedback({ text });
      setText('');
      await fetchFeedbacks();
    } catch (err: any) {
      setError(err.message || 'An error occurred.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleStatusChange = async (id: number, newStatus: string) => {
    try {
      await updateFeedbackStatus(id, { status: newStatus });
      // update local state optimistic
      setFeedbacks((prev) => 
        prev.map(f => f.id === id ? { ...f, status: newStatus } : f)
      );
    } catch (err) {
      console.error(err);
      fetchFeedbacks(); // revert if failed
    }
  };

  return (
    <div className="container">
      <header className="header">
        <h1>Feedback Flow</h1>
        <p>AI-Assisted Customer Insight Triage</p>
      </header>

      <main className="grid">
        {/* Left Column: Form */}
        <section>
          <div className="card">
            <h2>Submit Feedback</h2>
            <form onSubmit={handleSubmit} style={{ marginTop: '1rem' }}>
              <div className="form-group">
                <label>What are your thoughts on our product?</label>
                <textarea
                  className="input-field"
                  placeholder="I really love the new feature, but..."
                  value={text}
                  onChange={(e) => setText(e.target.value)}
                />
                {error && <p className="error-text">{error}</p>}
              </div>
              <button 
                type="submit" 
                className="btn-primary" 
                disabled={isLoading || text.length === 0}
              >
                {isLoading ? 'Analyzing...' : 'Submit Feedback'}
              </button>
            </form>
          </div>
        </section>

        {/* Right Column: List */}
        <section>
          <div className="feedback-list">
            {feedbacks.length === 0 ? (
              <div className="card" style={{ textAlign: 'center', color: 'var(--text-muted)' }}>
                No feedback items yet.
              </div>
            ) : (
              feedbacks.map((f) => (
                <FeedbackCard 
                  key={f.id} 
                  feedback={f} 
                  onStatusChange={handleStatusChange} 
                />
              ))
            )}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
