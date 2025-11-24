import React, { useState } from 'react';
import { FiSave, FiDownload, FiUpload, FiClock, FiInfo, FiGithub, FiShield } from 'react-icons/fi';

const Settings = () => {
  const [classTimes, setClassTimes] = useState({
    startTime: '08:00',
    lateTime: '08:15',
  });
  
  const [exportFormat, setExportFormat] = useState('csv');
  const [showSuccessMessage, setShowSuccessMessage] = useState(false);
  
  const handleSave = (e) => {
    e.preventDefault();
    // In a real application, this would save to backend/localStorage
    console.log('Saving settings:', {
      classTimes,
      exportFormat,
    });
    
    // Show success message
    setShowSuccessMessage(true);
    setTimeout(() => {
      setShowSuccessMessage(false);
    }, 3000);
  };
  
  const handleExport = () => {
    // In a real application, this would trigger an API call to export data
    alert('In a real application, this would export attendance data');
  };
  
  const handleReset = () => {
    const confirm = window.confirm('Are you sure you want to reset all settings to default?');
    if (confirm) {
      setClassTimes({
        startTime: '08:00',
        lateTime: '08:15',
      });
      setExportFormat('csv');
    }
  };

  return (
    <div className="flex flex-col gap-6 max-w-2xl mx-auto">
      <div className="flex flex-col sm:flex-row justify-between items-center gap-4">
        <h1 className="text-2xl font-bold text-white">Settings</h1>
      </div>
      
      {showSuccessMessage && (
        <div className="bg-status-ontime/20 text-status-ontime px-4 py-3 rounded-lg flex items-center">
          <FiInfo className="mr-2" />
          Settings saved successfully!
        </div>
      )}
      
      <form onSubmit={handleSave}>
        {/* Attendance Time Settings */}
        <div className="card p-5 mb-6">
          <div className="flex items-center mb-4">
            <FiClock className="text-accent mr-2" />
            <h2 className="text-xl font-semibold">Attendance Timing Rules</h2>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Class Start Time
              </label>
              <div className="relative">
                <input
                  type="time"
                  className="input w-full"
                  value={classTimes.startTime}
                  onChange={(e) => setClassTimes({ ...classTimes, startTime: e.target.value })}
                />
              </div>
              <p className="mt-1 text-xs text-gray-400">
                Students arriving after this time will be marked late
              </p>
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">
                Late Cutoff Time
              </label>
              <div className="relative">
                <input
                  type="time"
                  className="input w-full"
                  value={classTimes.lateTime}
                  onChange={(e) => setClassTimes({ ...classTimes, lateTime: e.target.value })}
                />
              </div>
              <p className="mt-1 text-xs text-gray-400">
                Students arriving after this time will be marked very late
              </p>
            </div>
          </div>
        </div>
        
        {/* Export Settings */}
        <div className="card p-5 mb-6">
          <div className="flex items-center mb-4">
            <FiDownload className="text-accent mr-2" />
            <h2 className="text-xl font-semibold">Export Settings</h2>
          </div>
          
          <div className="mb-4">
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Export Format
            </label>
            <div className="flex gap-3">
              <label className="inline-flex items-center">
                <input
                  type="radio"
                  className="form-radio text-accent"
                  name="exportFormat"
                  value="csv"
                  checked={exportFormat === 'csv'}
                  onChange={() => setExportFormat('csv')}
                />
                <span className="ml-2">CSV</span>
              </label>
              <label className="inline-flex items-center">
                <input
                  type="radio"
                  className="form-radio text-accent"
                  name="exportFormat"
                  value="excel"
                  checked={exportFormat === 'excel'}
                  onChange={() => setExportFormat('excel')}
                />
                <span className="ml-2">Excel</span>
              </label>
              <label className="inline-flex items-center">
                <input
                  type="radio"
                  className="form-radio text-accent"
                  name="exportFormat"
                  value="pdf"
                  checked={exportFormat === 'pdf'}
                  onChange={() => setExportFormat('pdf')}
                />
                <span className="ml-2">PDF</span>
              </label>
            </div>
          </div>
          
          <button
            type="button"
            className="btn-secondary flex items-center"
            onClick={handleExport}
          >
            <FiDownload className="mr-2" />
            Export Attendance Data
          </button>
        </div>
        
        {/* About Section */}
        <div className="card p-5 mb-6">
          <div className="flex items-center mb-4">
            <FiInfo className="text-accent mr-2" />
            <h2 className="text-xl font-semibold">About</h2>
          </div>
          
          <div className="text-gray-300 mb-4">
            <p className="mb-2">
              St. Joseph College QR Attendance System v1.0.0
            </p>
            <p className="text-sm text-gray-400">
              A modern, camera-based QR code attendance system for quick and accurate attendance tracking.
            </p>
          </div>
          
          <div className="flex gap-3">
            <a
              href="#"
              className="btn-outline flex items-center text-sm py-1 px-2"
              target="_blank"
              rel="noopener noreferrer"
            >
              <FiGithub className="mr-1" />
              Source Code
            </a>
            <a
              href="#"
              className="btn-outline flex items-center text-sm py-1 px-2"
              target="_blank"
              rel="noopener noreferrer"
            >
              <FiShield className="mr-1" />
              Privacy Policy
            </a>
          </div>
        </div>
        
        {/* Action Buttons */}
        <div className="flex justify-between">
          <button
            type="button"
            className="btn border border-status-verylate/30 text-status-verylate hover:bg-status-verylate/10"
            onClick={handleReset}
          >
            Reset to Default
          </button>
          
          <button
            type="submit"
            className="btn-primary flex items-center"
          >
            <FiSave className="mr-2" />
            Save Settings
          </button>
        </div>
      </form>
    </div>
  );
};

export default Settings; 