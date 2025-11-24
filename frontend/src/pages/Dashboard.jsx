import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { FiCalendar, FiSearch, FiCheckCircle, FiClock, FiAlertCircle, FiUser, FiUsers } from 'react-icons/fi';

const Dashboard = () => {
  const [attendanceData, setAttendanceData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [date, setDate] = useState(new Date().toISOString().split('T')[0]);
  const [search, setSearch] = useState('');
  const [stats, setStats] = useState({
    total: 0,
    onTime: 0,
    late: 0,
    veryLate: 0,
    absent: 0,
    percentage: 0
  });

  // Fetch attendance data
  useEffect(() => {
    const fetchAttendance = async () => {
      try {
        setLoading(true);
        const response = await axios.get(`/api/get-attendance?date=${date}`);
        
        if (response.data.success) {
          setAttendanceData(response.data.data || []);
          
          // Calculate stats
          const total = response.data.data.length;
          const onTime = response.data.data.filter(record => record.status === 'On Time').length;
          const late = response.data.data.filter(record => record.status === 'Late').length;
          const veryLate = response.data.data.filter(record => record.status === 'Very Late').length;
          
          // Assuming total class size is 40 students
          const totalStudents = 40;
          const absent = totalStudents - total;
          const percentage = total > 0 ? Math.round((total / totalStudents) * 100) : 0;
          
          setStats({
            total,
            onTime,
            late,
            veryLate,
            absent,
            percentage
          });
        } else {
          setError('Failed to load attendance data');
        }
      } catch (err) {
        console.error('Error fetching attendance:', err);
        setError('Error loading attendance data. Please try again.');
      } finally {
        setLoading(false);
      }
    };

    fetchAttendance();
  }, [date]);

  // Filter attendance data based on search term
  const filteredData = attendanceData.filter(record => {
    const searchTerm = search.toLowerCase();
    return (
      record.name.toLowerCase().includes(searchTerm) ||
      record.student_id.toLowerCase().includes(searchTerm) ||
      record.class.toLowerCase().includes(searchTerm)
    );
  });

  // Status badge component
  const StatusBadge = ({ status }) => {
    let className = '';
    let icon = null;
    
    switch(status) {
      case 'On Time':
        className = 'status-ontime';
        icon = <FiCheckCircle className="mr-1" />;
        break;
      case 'Late':
        className = 'status-late';
        icon = <FiClock className="mr-1" />;
        break;
      case 'Very Late':
        className = 'status-verylate';
        icon = <FiAlertCircle className="mr-1" />;
        break;
      default:
        className = 'status-absent';
        icon = <FiAlertCircle className="mr-1" />;
    }
    
    return (
      <div className={`flex items-center ${className}`}>
        {icon}
        <span>{status}</span>
      </div>
    );
  };

  return (
    <div className="flex flex-col gap-6">
      <div className="flex flex-col sm:flex-row justify-between items-center gap-4">
        <h1 className="text-2xl font-bold text-white">Attendance Dashboard</h1>
        
        <div className="flex items-center space-x-2">
          <FiCalendar className="text-gray-400" />
          <input
            type="date"
            value={date}
            onChange={(e) => setDate(e.target.value)}
            className="input py-1 px-2 text-sm"
          />
        </div>
      </div>
      
      {/* Stats Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="card bg-secondary/20 p-4">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-accent/10 rounded-full">
              <FiUsers className="w-5 h-5 text-accent" />
            </div>
            <div>
              <p className="text-gray-400 text-sm">Attendance</p>
              <h3 className="text-xl font-bold">{stats.percentage}%</h3>
            </div>
          </div>
        </div>
        
        <div className="card bg-secondary/20 p-4">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-status-ontime/10 rounded-full">
              <FiCheckCircle className="w-5 h-5 text-status-ontime" />
            </div>
            <div>
              <p className="text-gray-400 text-sm">On Time</p>
              <h3 className="text-xl font-bold">{stats.onTime}</h3>
            </div>
          </div>
        </div>
        
        <div className="card bg-secondary/20 p-4">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-status-late/10 rounded-full">
              <FiClock className="w-5 h-5 text-status-late" />
            </div>
            <div>
              <p className="text-gray-400 text-sm">Late</p>
              <h3 className="text-xl font-bold">{stats.late + stats.veryLate}</h3>
            </div>
          </div>
        </div>
        
        <div className="card bg-secondary/20 p-4">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-status-absent/10 rounded-full">
              <FiUser className="w-5 h-5 text-status-absent" />
            </div>
            <div>
              <p className="text-gray-400 text-sm">Absent</p>
              <h3 className="text-xl font-bold">{stats.absent}</h3>
            </div>
          </div>
        </div>
      </div>
      
      {/* Search and Table */}
      <div className="card">
        <div className="p-4 border-b border-secondary">
          <div className="relative">
            <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <FiSearch className="h-5 w-5 text-gray-400" />
            </div>
            <input
              type="text"
              placeholder="Search by name, ID or class..."
              className="input pl-10 w-full"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
          </div>
        </div>
        
        {loading ? (
          <div className="flex justify-center items-center p-8">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-accent"></div>
          </div>
        ) : error ? (
          <div className="p-8 text-center text-status-verylate">
            <p>{error}</p>
          </div>
        ) : filteredData.length === 0 ? (
          <div className="p-8 text-center text-gray-400">
            <p>No attendance records found for this date.</p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-secondary">
              <thead className="bg-secondary/20">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">
                    Name
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">
                    ID
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">
                    Class
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">
                    Time
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-300 uppercase tracking-wider">
                    Status
                  </th>
                </tr>
              </thead>
              <tbody className="divide-y divide-secondary/50">
                {filteredData.map((record, index) => (
                  <tr key={index} className="hover:bg-secondary/10">
                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                      {record.name}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-300">
                      {record.student_id}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-300">
                      {record.class}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-300">
                      {record.time}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <StatusBadge status={record.status} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};

export default Dashboard; 