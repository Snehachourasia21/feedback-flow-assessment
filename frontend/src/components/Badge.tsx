import React from 'react';

interface BadgeProps {
  children: React.ReactNode;
  type?: 'positive' | 'negative' | 'neutral' | 'status-new' | 'status-resolved';
}

export const Badge: React.FC<BadgeProps> = ({ children, type = 'neutral' }) => {
  return (
    <span className={`badge ${type}`}>
      {children}
    </span>
  );
};
