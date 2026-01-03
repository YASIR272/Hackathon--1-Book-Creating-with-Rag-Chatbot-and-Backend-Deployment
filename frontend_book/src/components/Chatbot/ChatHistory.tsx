import React from 'react';
import ChatMessage from './ChatMessage';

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

interface ChatHistoryProps {
  messages: Message[];
}

const ChatHistory: React.FC<ChatHistoryProps> = ({ messages }) => {
  return (
    <div className="chat-history">
      {messages.length === 0 ? (
        <div className="empty-chat-message">
          <p>Start a conversation by asking a question about the book!</p>
          <p>You can also select text on the page and ask questions about it specifically.</p>
        </div>
      ) : (
        messages.map((message) => (
          <ChatMessage key={message.id} message={message} />
        ))
      )}
    </div>
  );
};

export default ChatHistory;