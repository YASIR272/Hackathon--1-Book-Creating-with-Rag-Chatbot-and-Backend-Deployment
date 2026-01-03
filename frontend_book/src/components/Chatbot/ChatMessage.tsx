import React from 'react';

interface Message {
  id: string;
  content: string;
  role: 'user' | 'assistant';
  timestamp: Date;
  sources?: Array<{
    document_path: string;
    section_title: string;
    similarity_score: number;
  }>;
}

interface ChatMessageProps {
  message: Message;
}

const ChatMessage: React.FC<ChatMessageProps> = ({ message }) => {
  return (
    <div className={`message ${message.role}`}>
      <div className="message-content">
        <div className="content-text">{message.content}</div>

        {message.sources && message.sources.length > 0 && (
          <div className="sources">
            <strong>Sources:</strong>
            <ul>
              {message.sources.map((source, index) => (
                <li key={index}>
                  <span className="source-path">{source.document_path}</span>
                  {source.section_title && <span className="section-title"> ({source.section_title})</span>}
                  <span className="similarity-score"> (Score: {(source.similarity_score * 100).toFixed(1)}%)</span>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
      <div className="message-timestamp">
        {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
      </div>
    </div>
  );
};

export default ChatMessage;