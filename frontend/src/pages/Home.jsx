import React from 'react';
import { Link } from 'react-router-dom';
import { FiCamera, FiGrid, FiSettings, FiDatabase, FiCode } from 'react-icons/fi';

const Home = () => {
  return (
    <div className="flex flex-col gap-8 max-w-4xl mx-auto">
      <div className="text-center py-6">
        <h1 className="text-3xl md:text-4xl font-bold text-white mb-4">
          UNI-CORE Attendance System
        </h1>
        <p className="text-gray-400 max-w-2xl mx-auto">
          A modern, camera-based QR code attendance system for quick and accurate student attendance tracking
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* QR Scanner Card */}
        <Link 
          to="/scanner" 
          className="card bg-secondary/20 p-6 hover:bg-secondary/30 transition-all hover:shadow-lg"
        >
          <div className="flex items-center gap-4 mb-4">
            <div className="p-3 bg-accent/10 rounded-full">
              <FiCamera className="w-8 h-8 text-accent" />
            </div>
            <h2 className="text-xl font-bold">QR Scanner</h2>
          </div>
          <p className="text-gray-400 mb-4">
            Scan student QR codes to mark attendance with real-time status feedback
          </p>
          <div className="flex justify-end">
            <span className="btn-primary text-sm">Open Scanner</span>
          </div>
        </Link>

        {/* Dashboard Card */}
        <Link 
          to="/dashboard" 
          className="card bg-secondary/20 p-6 hover:bg-secondary/30 transition-all hover:shadow-lg"
        >
          <div className="flex items-center gap-4 mb-4">
            <div className="p-3 bg-accent/10 rounded-full">
              <FiGrid className="w-8 h-8 text-accent" />
            </div>
            <h2 className="text-xl font-bold">Attendance Dashboard</h2>
          </div>
          <p className="text-gray-400 mb-4">
            View and manage attendance records with filtering and search capabilities
          </p>
          <div className="flex justify-end">
            <span className="btn-primary text-sm">View Dashboard</span>
          </div>
        </Link>

        {/* QR Generator Card */}
        <a 
          href="/qr-generator" 
          className="card bg-secondary/20 p-6 hover:bg-secondary/30 transition-all hover:shadow-lg"
          onClick={(e) => {
            e.preventDefault();
            window.open('/qr-generator.html', '_blank');
          }}
        >
          <div className="flex items-center gap-4 mb-4">
            <div className="p-3 bg-accent/10 rounded-full">
              <FiCode className="w-8 h-8 text-accent" />
            </div>
            <h2 className="text-xl font-bold">QR Code Generator</h2>
          </div>
          <p className="text-gray-400 mb-4">
            Generate QR codes for students to be used with the attendance system
          </p>
          <div className="flex justify-end">
            <span className="btn-primary text-sm">Generate QR Codes</span>
          </div>
        </a>

        {/* Settings Card */}
        <Link 
          to="/settings" 
          className="card bg-secondary/20 p-6 hover:bg-secondary/30 transition-all hover:shadow-lg"
        >
          <div className="flex items-center gap-4 mb-4">
            <div className="p-3 bg-accent/10 rounded-full">
              <FiSettings className="w-8 h-8 text-accent" />
            </div>
            <h2 className="text-xl font-bold">Settings</h2>
          </div>
          <p className="text-gray-400 mb-4">
            Configure attendance rules, export options, and manage system settings
          </p>
          <div className="flex justify-end">
            <span className="btn-primary text-sm">Configure Settings</span>
          </div>
        </Link>
      </div>

      {/* Additional Information */}
      <div className="card p-6 mt-4">
        <h2 className="text-xl font-bold mb-4 flex items-center">
          <FiDatabase className="mr-2" /> Current Status
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="p-3 bg-secondary/20 rounded-lg">
            <p className="text-gray-400 text-sm">Backend Server</p>
            <p className="font-semibold text-status-ontime">Running on port 5000</p>
          </div>
          <div className="p-3 bg-secondary/20 rounded-lg">
            <p className="text-gray-400 text-sm">Frontend Server</p>
            <p className="font-semibold text-status-ontime">Running on port 3000</p>
          </div>
          <div className="p-3 bg-secondary/20 rounded-lg">
            <p className="text-gray-400 text-sm">Database</p>
            <p className="font-semibold text-status-ontime">CSV Storage Active</p>
          </div>
        </div>
      </div>

      {/* Camera Permission Info */}
      <div className="card bg-secondary/20 p-6 border-l-4 border-accent">
        <h3 className="font-bold mb-2">Camera Permissions</h3>
        <p className="text-gray-400 text-sm">
          The scanner requires camera access to read QR codes. You will be prompted to allow camera access when you open the scanner. Make sure to allow this permission for the system to work properly.
        </p>
      </div>
    </div>
  );
};

export default Home; 