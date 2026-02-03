import React, { useState, useEffect } from 'react';
import { dataService } from '../services/api';
import {
  Upload,
  Database,
  AlertTriangle,
  Thermometer
} from 'lucide-react';

import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  PieChart,
  Pie,
  Cell
} from 'recharts';

const Dashboard = () => {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const response = await dataService.getDashboard();
      setDashboardData(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to load dashboard');
      setDashboardData({
        total_uploads: 0,
        data_points: 0,
        recent_uploads: []
      });
    } finally {
      setLoading(false);
    }
  };

  /* ----------- Stats ----------- */
  const statsCards = [
    {
      title: 'Total Uploads',
      value: dashboardData?.total_uploads || 0,
      icon: Upload,
      color: 'bg-blue-500',
    },
    {
      title: 'Data Points',
      value: dashboardData?.data_points || 0,
      icon: Database,
      color: 'bg-green-500',
    },
    {
      title: 'Active Equipment',
      value: dashboardData?.data_points || 0,
      icon: Thermometer,
      color: 'bg-purple-500',
    },
    {
      title: 'Anomalies',
      value: 0,
      icon: AlertTriangle,
      color: 'bg-red-500',
    }
  ];

  /* Demo charts */
  const temperatureData = [
    { name: 'Jan', avg: 65, max: 75, min: 55 },
    { name: 'Feb', avg: 68, max: 78, min: 58 },
    { name: 'Mar', avg: 72, max: 82, min: 62 },
    { name: 'Apr', avg: 75, max: 85, min: 65 },
    { name: 'May', avg: 78, max: 88, min: 68 },
    { name: 'Jun', avg: 82, max: 92, min: 72 }
  ];

  const equipmentData = [
    { name: 'Pump', value: 4 },
    { name: 'Valve', value: 3 },
    { name: 'Reactor', value: 2 },
    { name: 'Compressor', value: 2 }
  ];

  const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

  if (loading && !dashboardData) {
    return <div className="p-10 text-center">Loading dashboard...</div>;
  }

  return (
    <div className="space-y-6">

      {/* HEADER */}
      <div>
        <h1 className="text-2xl font-bold">Equipment Dashboard</h1>
        <p className="text-gray-600">Monitor chemical equipment</p>
      </div>

      {/* STATS */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {statsCards.map((stat, i) => (
          <div key={i} className="bg-white p-6 border rounded-lg shadow-sm">
            <div className="flex justify-between">
              <div>
                <p className="text-sm text-gray-500">{stat.title}</p>
                <p className="text-2xl font-bold">{stat.value}</p>
              </div>
              <div className={`${stat.color} p-3 rounded-lg`}>
                <stat.icon className="text-white w-6 h-6" />
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* CHARTS */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

        <div className="bg-white p-6 border rounded-lg shadow-sm">
          <h3 className="font-semibold mb-3">Temperature Trends</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={temperatureData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name"/>
                <YAxis/>
                <Tooltip/>
                <Legend/>
                <Line dataKey="avg" stroke="#3b82f6"/>
                <Line dataKey="max" stroke="#ef4444"/>
                <Line dataKey="min" stroke="#10b981"/>
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="bg-white p-6 border rounded-lg shadow-sm">
          <h3 className="font-semibold mb-3">Equipment Distribution</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={equipmentData} dataKey="value" outerRadius={80}>
                  {equipmentData.map((e, i) => (
                    <Cell key={i} fill={COLORS[i % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip/>
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

      </div>

      {/* RECENT UPLOADS */}
      <div className="bg-white border rounded-lg shadow-sm">
        <div className="px-6 py-4 border-b font-semibold">
          Recent Uploads
        </div>

        {dashboardData?.recent_uploads?.map((upload) => (
          <div key={upload.id} className="px-6 py-4 flex justify-between border-b">
            <div>
              <p className="font-medium">{upload.name}</p>
              <p className="text-sm text-gray-500">
                {new Date(upload.uploaded_at).toLocaleDateString()}
              </p>
            </div>

            <div className="text-right">
              <p>{upload.rows} rows</p>
              <span className="text-xs bg-green-100 px-2 py-1 rounded">
                {upload.status}
              </span>
            </div>
          </div>
        ))}

      </div>

    </div>
  );
};

export default Dashboard;
