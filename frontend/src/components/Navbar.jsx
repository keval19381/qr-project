import React, { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { FiHome, FiCamera, FiGrid, FiSettings, FiMenu, FiX } from 'react-icons/fi';

const Navbar = ({ darkMode, setDarkMode }) => {
  const [isOpen, setIsOpen] = useState(false);
  const location = useLocation();

  const navLinks = [
    { name: 'Home', path: '/', icon: <FiHome className="w-5 h-5" /> },
    { name: 'Scanner', path: '/scanner', icon: <FiCamera className="w-5 h-5" /> },
    { name: 'Dashboard', path: '/dashboard', icon: <FiGrid className="w-5 h-5" /> },
    { name: 'Settings', path: '/settings', icon: <FiSettings className="w-5 h-5" /> },
  ];

  const toggleMenu = () => {
    setIsOpen(!isOpen);
  };

  return (
    <>
      {/* Top navbar */}
      <nav className="fixed top-0 w-full bg-primary z-10 shadow-lg">
        <div className="container mx-auto px-4">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <img 
                src="/logo192.png" 
                alt="UNI-CORE" 
                className="h-8 w-8 mr-2" 
              />
              <span className="text-accent font-semibold text-lg">UNI-CORE</span>
            </div>

            {/* Mobile menu button */}
            <div className="md:hidden">
              <button
                className="text-gray-300 hover:text-white focus:outline-none"
                onClick={toggleMenu}
              >
                {isOpen ? (
                  <FiX className="w-6 h-6" />
                ) : (
                  <FiMenu className="w-6 h-6" />
                )}
              </button>
            </div>

            {/* Desktop menu */}
            <div className="hidden md:flex items-center space-x-4">
              {navLinks.map((link) => (
                <Link
                  key={link.path}
                  to={link.path}
                  className={`flex items-center px-3 py-2 rounded-md text-sm font-medium ${
                    location.pathname === link.path
                      ? 'bg-accent text-white'
                      : 'text-gray-300 hover:bg-secondary hover:text-white'
                  }`}
                >
                  {link.icon}
                  <span className="ml-2">{link.name}</span>
                </Link>
              ))}
            </div>
          </div>
        </div>
      </nav>

      {/* Mobile menu */}
      <div className={`md:hidden fixed bottom-0 w-full bg-primary z-10 shadow-lg transition-transform duration-300 ${isOpen ? "translate-y-0" : "translate-y-full"}`}>
        <div className="container mx-auto">
          <div className="grid grid-cols-4 py-2">
            {navLinks.map((link) => (
              <Link
                key={link.path}
                to={link.path}
                className={`flex flex-col items-center p-2 rounded-md ${
                  location.pathname === link.path
                    ? 'text-accent'
                    : 'text-gray-300'
                }`}
                onClick={() => setIsOpen(false)}
              >
                <div className={`p-1 ${location.pathname === link.path ? 'bg-accent/10 rounded-lg' : ''}`}>
                  {link.icon}
                </div>
                <span className="text-xs mt-1">{link.name}</span>
              </Link>
            ))}
          </div>
        </div>
      </div>

      {/* Fixed bottom navigation for mobile */}
      <div className="md:hidden fixed bottom-0 w-full bg-primary z-10 shadow-lg">
        <div className="container mx-auto">
          <div className="grid grid-cols-4 py-2">
            {navLinks.map((link) => (
              <Link
                key={link.path}
                to={link.path}
                className={`flex flex-col items-center p-2 rounded-md ${
                  location.pathname === link.path
                    ? 'text-accent'
                    : 'text-gray-300'
                }`}
              >
                <div className={`p-1 ${location.pathname === link.path ? 'bg-accent/10 rounded-lg' : ''}`}>
                  {link.icon}
                </div>
                <span className="text-xs mt-1">{link.name}</span>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </>
  );
};

export default Navbar; 