import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import { FiCamera, FiCheck, FiX, FiClock, FiInfo, FiAlertCircle } from 'react-icons/fi';
import jsQR from 'jsqr';

const Scanner = () => {
  const [scanning, setScanning] = useState(false);
  const [scanResult, setScanResult] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [permissionDenied, setPermissionDenied] = useState(false);
  const [cameraStream, setCameraStream] = useState(null);
  
  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  // Start the camera
  const startCamera = async () => {
    try {
      setError('');
      setScanResult(null);
      
      // Request camera access
      const stream = await navigator.mediaDevices.getUserMedia({
        video: { 
          facingMode: 'environment',
          width: { ideal: 1280 },
          height: { ideal: 720 }
        }
      });
      
      // Set stream to video element
      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        setCameraStream(stream);
        setPermissionDenied(false);
        setScanning(true);
        
        // Start scanning
        setTimeout(() => {
          scanQRCode();
        }, 1000);
      }
    } catch (err) {
      console.error('Error accessing camera:', err);
      setPermissionDenied(true);
      setError('Camera access denied. Please check your browser settings.');
    }
  };

  // Stop the camera
  const stopCamera = () => {
    if (cameraStream) {
      cameraStream.getTracks().forEach(track => track.stop());
      setCameraStream(null);
    }
    setScanning(false);
  };

  // Reset scanner state
  const resetScanner = () => {
    stopCamera();
    setScanResult(null);
    setError('');
    setPermissionDenied(false);
  };

  // Scan QR code from video
  const scanQRCode = () => {
    if (!scanning || !videoRef.current || !canvasRef.current) return;

    const canvas = canvasRef.current;
    const video = videoRef.current;
    const context = canvas.getContext('2d');

    // Check if video is ready
    if (video.readyState === video.HAVE_ENOUGH_DATA) {
      // Set canvas dimensions
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      
      // Draw video frame to canvas
      context.drawImage(video, 0, 0, canvas.width, canvas.height);
      
      try {
        // Get image data for QR detection
        const imageData = context.getImageData(0, 0, canvas.width, canvas.height);
        
        // Process with jsQR
        const code = jsQR(imageData.data, imageData.width, imageData.height, {
          inversionAttempts: "dontInvert",
        });
        
        if (code) {
          console.log("QR Code detected:", code.data);
          processQRCode(code.data);
          return; // Stop scanning if QR is found
        }
      } catch (error) {
        console.error("QR scanning error:", error);
      }
    }
    
    // Continue scanning if still active
    if (scanning) {
      requestAnimationFrame(scanQRCode);
    }
  };

  // Process QR code data
  const processQRCode = async (qrData) => {
    try {
      setLoading(true);
      
      // Submit the scanned data to server
      const response = await axios.post('/api/mark-attendance', {
        qrData: qrData
      });
      
      // Stop camera
      stopCamera();
      
      // Set the result
      setScanResult(response.data);
      setLoading(false);
    } catch (err) {
      console.error("Error processing QR code:", err);
      setError(err.response?.data?.message || 'Failed to process QR code. Please try again.');
      setLoading(false);
    }
  };

  // Manually test with a QR code
  const testQRCode = async () => {
    try {
      setLoading(true);
      
      // Submit test QR data
      const testData = JSON.stringify({
        student_id: "SJC001",
        name: "John Smith",
        class: "BCA 1st Year"
      });
      
      const response = await axios.post('/api/mark-attendance', {
        qrData: testData
      });
      
      // Stop camera
      stopCamera();
      
      // Set the result
      setScanResult(response.data);
      setLoading(false);
    } catch (err) {
      console.error("Error processing test QR code:", err);
      setError(err.response?.data?.message || 'Failed to process QR code. Please try again.');
      setLoading(false);
    }
  };

  // Clean up when component unmounts
  useEffect(() => {
    return () => {
      if (cameraStream) {
        cameraStream.getTracks().forEach(track => track.stop());
      }
    };
  }, [cameraStream]);

  // Status badge component
  const StatusBadge = ({ status }) => {
    let badgeClass = '';
    let icon = null;
    
    switch(status) {
      case 'On Time':
        badgeClass = 'status-ontime';
        icon = <FiCheck className="mr-1" />;
        break;
      case 'Late':
        badgeClass = 'status-late';
        icon = <FiClock className="mr-1" />;
        break;
      case 'Very Late':
        badgeClass = 'status-verylate';
        icon = <FiClock className="mr-1" />;
        break;
      case 'Already Marked':
        badgeClass = 'status-absent';
        icon = <FiInfo className="mr-1" />;
        break;
      default:
        badgeClass = 'status-absent';
        icon = <FiInfo className="mr-1" />;
    }
    
    return (
      <div className={`flex items-center ${badgeClass} px-3 py-1 rounded-full text-sm font-medium`}>
        {icon}
        {status}
      </div>
    );
  };

  return (
    <div className="flex flex-col gap-6 max-w-md mx-auto">
      <div className="flex flex-col items-center">
        <h1 className="text-2xl font-bold text-white mb-2">QR Attendance Scanner</h1>
        <p className="text-gray-400 text-center">
          Scan your student QR code to mark attendance
        </p>
      </div>

      {permissionDenied ? (
        <div className="card flex flex-col items-center justify-center p-6 bg-secondary/20">
          <FiAlertCircle className="w-12 h-12 text-status-verylate mb-4" />
          <h2 className="text-xl font-bold mb-2">Camera Access Denied</h2>
          <p className="text-center text-gray-400 mb-4">
            Please allow camera access in your browser settings to use the scanner.
          </p>
          <div className="flex flex-col w-full gap-3">
            <button
              className="btn-primary"
              onClick={startCamera}
            >
              Request Camera Access
            </button>
            <button 
              className="btn-secondary"
              onClick={testQRCode}
            >
              Test with Sample QR
            </button>
          </div>
        </div>
      ) : error ? (
        <div className="card flex flex-col items-center justify-center p-6 bg-secondary/20">
          <FiX className="w-12 h-12 text-status-verylate mb-4" />
          <h2 className="text-xl font-bold mb-2">Error</h2>
          <p className="text-center text-gray-400 mb-4">{error}</p>
          <button className="btn-primary" onClick={resetScanner}>
            Try Again
          </button>
        </div>
      ) : scanResult ? (
        <div className="card p-6 bg-secondary/20">
          <div className="flex justify-between items-start mb-4">
            <h2 className="text-xl font-semibold">Attendance Marked</h2>
            <StatusBadge status={scanResult.status} />
          </div>
          
          <div className="mb-4">
            <h3 className="text-lg font-semibold">{scanResult.student.name}</h3>
            <div className="text-gray-400 text-sm">
              <p>ID: {scanResult.student.student_id}</p>
              <p>Class: {scanResult.student.class}</p>
              <p>Time: {scanResult.time}</p>
            </div>
          </div>
          
          <div className="mt-6">
            <button
              className="btn-primary w-full"
              onClick={resetScanner}
            >
              Scan Another
            </button>
          </div>
        </div>
      ) : scanning ? (
        <div className="card overflow-hidden">
          <div className="relative w-full h-[350px] rounded-xl overflow-hidden bg-black">
            <video 
              ref={videoRef}
              className="absolute inset-0 w-full h-full object-cover"
              autoPlay
              playsInline
              muted
            ></video>
            <canvas 
              ref={canvasRef} 
              className="hidden"
            ></canvas>
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="w-64 h-64 border-2 border-accent rounded-lg"></div>
            </div>
          </div>
          
          <div className="flex justify-center mt-4">
            <button 
              onClick={resetScanner}
              className="btn-outline mr-2"
            >
              Cancel
            </button>
            <button 
              onClick={testQRCode}
              className="btn-primary"
            >
              Test QR Code
            </button>
          </div>
        </div>
      ) : (
        <div className="card flex flex-col items-center justify-center p-6 bg-secondary/20 hover:bg-secondary/30 transition-all cursor-pointer" onClick={startCamera}>
          <div className="w-20 h-20 bg-accent/10 rounded-full flex items-center justify-center mb-4">
            <FiCamera className="w-10 h-10 text-accent" />
          </div>
          <h2 className="text-xl font-bold mb-2">Start Scanning</h2>
          <p className="text-center text-gray-400 mb-4">
            Tap to access camera and scan student QR code
          </p>
          <button
            className="btn-primary flex items-center"
            onClick={startCamera}
          >
            <FiCamera className="mr-2" /> Start Scanner
          </button>
        </div>
      )}

      {loading && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <div className="card rounded-lg p-6 shadow-xl">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-accent mx-auto"></div>
            <p className="text-white text-center mt-4">Processing...</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default Scanner; 