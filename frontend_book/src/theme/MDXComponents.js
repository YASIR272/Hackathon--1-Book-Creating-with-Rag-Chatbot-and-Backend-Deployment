import React from 'react';
import Chatbot from '../components/Chatbot/Chatbot';

// Extend the default MDX components to include our chatbot
const ChatbotWrapper = (props) => {
  // Only render the chatbot on the client side
  const [isClient, setIsClient] = React.useState(false);

  React.useEffect(() => {
    setIsClient(true);
  }, []);

  return isClient ? <Chatbot {...props} /> : <div>Loading chatbot...</div>;
};

// Default MDX components
const DefaultMDXComponents = {
  // Add the chatbot component to be available globally
  Chatbot: ChatbotWrapper,
};

export default DefaultMDXComponents;