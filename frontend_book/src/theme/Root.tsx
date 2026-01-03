import React, { useState, useEffect } from 'react';
import Chatbot from '../components/Chatbot/Chatbot';

const Root = ({ children }) => {
  const [isClient, setIsClient] = useState(false);

  useEffect(() => {
    setIsClient(true);
  }, []);

  return (
    <>
      {children}
      {isClient && <Chatbot />}
    </>
  );
};

export default Root;