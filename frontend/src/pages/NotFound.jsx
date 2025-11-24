import React from 'react';
import { Link } from 'react-router-dom';
import { FiAlertTriangle, FiArrowLeft } from 'react-icons/fi';

const NotFound = () => {
  return (
    <div className="flex flex-col items-center justify-center min-h-[60vh] text-center px-4">
      <div className="w-24 h-24 bg-accent/10 rounded-full flex items-center justify-center mb-6">
        <FiAlertTriangle className="w-12 h-12 text-accent" />
      </div>
      
      <h1 className="text-4xl font-bold mb-2">404</h1>
      <h2 className="text-xl mb-4">Page Not Found</h2>
      
      <p className="text-gray-400 max-w-md mb-8">
        The page you are looking for might have been removed, had its name changed, or is temporarily unavailable.
      </p>
      
      <Link 
        to="/" 
        className="btn-primary flex items-center"
      >
        <FiArrowLeft className="mr-2" />
        Back to Home
      </Link>
    </div>
  );
};

export default NotFound; 