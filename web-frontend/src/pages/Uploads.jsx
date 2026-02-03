import React, { useState, useEffect } from 'react';
import { dataService } from '../services/api';
import { useNavigate } from 'react-router-dom';
import { 
  Upload, 
  Trash2, 
  Eye, 
  Download, 
  FileText,
  AlertCircle,
  CheckCircle,
  RefreshCw
} from 'lucide-react';

const Uploads = () => {
  const [uploads, setUploads] = useState([]);
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [uploadError, setUploadError] = useState(null);
  const [successMessage, setSuccessMessage] = useState(null);
  const navigate = useNavigate();

  const fetchUploads = async () => {
    try {
      setLoading(true);
      setError(null);
      
      const response = await dataService.getUploads();
      let uploadData = [];
      
      if (response?.data) {
        if (Array.isArray(response.data)) {
          uploadData = response.data;
        } else if (Array.isArray(response.data.results)) {
          uploadData = response.data.results;
        } else if (response.data.data && Array.isArray(response.data.data)) {
          uploadData = response.data.data;
        }
      }
      
      setUploads(uploadData);
    } catch (err) {
      console.error('Failed to fetch uploads:', err);
      setError('Failed to load uploads. Please try again.');
      setUploads([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchUploads();
  }, []);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    
    if (!selectedFile) {
      setFile(null);
      return;
    }
    
    if (!selectedFile.name.toLowerCase().endsWith('.csv')) {
      setUploadError('Please select a CSV file');
      setFile(null);
      e.target.value = '';
      return;
    }
    
    if (selectedFile.size > 50 * 1024 * 1024) {
      setUploadError('File size must be less than 50MB');
      setFile(null);
      e.target.value = '';
      return;
    }
    
    setUploadError(null);
    setFile(selectedFile);
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    
    if (!file) {
      setUploadError('Please select a file to upload');
      return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    setUploading(true);
    setUploadError(null);
    setSuccessMessage(null);
    
    try {
      await dataService.uploadCSV(formData);
      
      setFile(null);
      document.getElementById('fileInput').value = '';
      
      setSuccessMessage('File uploaded successfully! Processing may take a few moments.');
      
      await fetchUploads();
      
      setTimeout(() => {
        setSuccessMessage(null);
      }, 5000);
      
    } catch (err) {
      console.error('Upload failed:', err);
      
      let errorMessage = 'Upload failed';
      
      if (err.response) {
        if (err.response.status === 413) {
          errorMessage = 'File too large. Maximum size is 50MB';
        } else if (err.response.status === 400) {
          errorMessage = err.response.data?.error || 'Invalid CSV format';
        } else if (err.response.status === 401) {
          errorMessage = 'Session expired. Please login again';
          setTimeout(() => navigate('/login'), 2000);
        } else if (err.response.status === 404) {
          errorMessage = 'API endpoint not found. Please check backend server.';
        }
      } else if (err.request) {
        errorMessage = 'Network error. Please check your connection';
      }
      
      setUploadError(errorMessage);
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this dataset? This action cannot be undone.')) {
      return;
    }
    
    try {
      await dataService.deleteUpload(id);
      setUploads(uploads.filter(u => u.id !== id));
      alert('Dataset deleted successfully');
    } catch (err) {
      console.error('Delete failed:', err);
      alert('Failed to delete dataset. Please try again.');
    }
  };

  const handleExport = async (id) => {
    try {
      const response = await dataService.exportData(id, 'csv');
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `dataset_${id}.csv`);
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (err) {
      console.error('Export failed:', err);
      alert('Export failed. Please try again.');
    }
  };

  const safeUploads = Array.isArray(uploads) ? uploads : [];

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[400px]">
        <div className="text-center">
          <RefreshCw className="w-8 h-8 animate-spin mx-auto text-blue-600" />
          <p className="mt-4 text-gray-600">Loading uploads...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Data Management</h1>
          <p className="text-gray-600 mt-1">Upload and manage your CSV datasets</p>
        </div>
        <button
          onClick={fetchUploads}
          className="flex items-center text-sm text-gray-600 hover:text-gray-900 mt-4 md:mt-0"
        >
          <RefreshCw className="w-4 h-4 mr-1" />
          Refresh
        </button>
      </div>

      {/* Messages */}
      {error && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-4">
          <div className="flex items-center">
            <AlertCircle className="w-5 h-5 text-red-500 mr-2" />
            <span className="text-red-800">{error}</span>
          </div>
        </div>
      )}
      
      {successMessage && (
        <div className="bg-green-50 border border-green-200 rounded-lg p-4">
          <div className="flex items-center">
            <CheckCircle className="w-5 h-5 text-green-500 mr-2" />
            <span className="text-green-800">{successMessage}</span>
          </div>
        </div>
      )}

      {/* Upload Card */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-lg font-semibold mb-4 text-gray-900">Upload New Dataset</h2>
        
        <form onSubmit={handleUpload} className="space-y-4">
          <div className="flex flex-col sm:flex-row gap-4 items-start sm:items-center">
            <div className="flex-1 w-full">
              <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center hover:border-blue-500 transition-colors">
                <input 
                  id="fileInput"
                  type="file" 
                  accept=".csv"
                  onChange={handleFileChange}
                  className="hidden"
                  disabled={uploading}
                />
                <label htmlFor="fileInput" className="cursor-pointer flex flex-col items-center">
                  <Upload className="w-10 h-10 text-gray-400 mb-3" />
                  <span className="text-blue-600 font-medium">Click to select CSV file</span>
                  <span className="text-sm text-gray-500 mt-1">or drag and drop</span>
                  <span className="text-xs text-gray-400 mt-2">Maximum file size: 50MB</span>
                </label>
              </div>
              
              {file && (
                <div className="mt-4 p-4 bg-blue-50 rounded-lg">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center">
                      <FileText className="w-5 h-5 text-blue-600 mr-3" />
                      <div>
                        <p className="font-medium text-gray-900">{file.name}</p>
                        <p className="text-sm text-gray-600">
                          Size: {(file.size / 1024 / 1024).toFixed(2)} MB
                        </p>
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => {
                        setFile(null);
                        document.getElementById('fileInput').value = '';
                      }}
                      className="text-red-600 hover:text-red-800 text-sm"
                    >
                      Remove
                    </button>
                  </div>
                </div>
              )}
            </div>
            
            <button 
              type="submit" 
              disabled={!file || uploading}
              className="w-full sm:w-auto bg-blue-600 text-white px-6 py-3 rounded-lg 
                hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed 
                transition-colors font-medium flex items-center justify-center min-w-[120px]"
            >
              {uploading ? (
                <>
                  <RefreshCw className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" />
                  Uploading...
                </>
              ) : 'Upload CSV'}
            </button>
          </div>
          
          {uploadError && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-3">
              <div className="flex items-center">
                <AlertCircle className="w-4 h-4 text-red-500 mr-2" />
                <span className="text-red-800 text-sm">{uploadError}</span>
              </div>
            </div>
          )}
        </form>
      </div>

      {/* Uploads Table */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-lg font-semibold text-gray-900">Your Datasets</h2>
          {safeUploads.length > 0 && (
            <p className="text-sm text-gray-600 mt-1">
              Showing {safeUploads.length} dataset{safeUploads.length !== 1 ? 's' : ''}
            </p>
          )}
        </div>
        
        {safeUploads.length === 0 ? (
          <div className="px-6 py-16 text-center">
            <FileText className="w-16 h-16 text-gray-400 mx-auto mb-4" />
            <h3 className="text-lg font-medium text-gray-900 mb-2">No datasets found</h3>
            <p className="text-gray-600 max-w-md mx-auto">
              Upload a CSV file to visualize chemical equipment parameters.
              Supported columns: equipment_id, temperature, pressure, flow_rate, timestamp
            </p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    File
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Upload Date
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Size
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Status
                  </th>
                  <th className="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Actions
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {safeUploads.map((upload) => (
                  <tr key={upload.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4">
                      <div className="flex items-center">
                        <FileText className="w-5 h-5 text-blue-600 mr-3" />
                        <div>
                          <div className="text-sm font-medium text-gray-900">
                            {upload.filename || 'Unnamed'}
                          </div>
                          <div className="text-sm text-gray-500">
                            ID: #{upload.id} • {upload.row_count?.toLocaleString() || '0'} rows
                          </div>
                        </div>
                      </div>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {upload.uploaded_at 
                        ? new Date(upload.uploaded_at).toLocaleDateString()
                        : 'Unknown'
                      }
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {upload.file_size 
                        ? `${(upload.file_size / 1024 / 1024).toFixed(2)} MB`
                        : 'N/A'
                      }
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap">
                      <span className={`px-3 py-1 text-xs rounded-full font-medium ${
                        upload.status === 'processed' 
                          ? 'bg-green-100 text-green-800' 
                          : upload.status === 'processing'
                          ? 'bg-yellow-100 text-yellow-800'
                          : 'bg-gray-100 text-gray-800'
                      }`}>
                        {upload.status || 'pending'}
                      </span>
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium space-x-2">
                      <button
                        onClick={() => navigate(`/preview/${upload.id}`)}
                        className="text-blue-600 hover:text-blue-900 inline-flex items-center"
                        title="Preview"
                      >
                        <Eye className="w-4 h-4 mr-1" />
                        View
                      </button>
                      <button
                        onClick={() => handleExport(upload.id)}
                        className="text-green-600 hover:text-green-900 inline-flex items-center"
                        title="Export"
                      >
                        <Download className="w-4 h-4 mr-1" />
                        Export
                      </button>
                      <button
                        onClick={() => handleDelete(upload.id)}
                        className="text-red-600 hover:text-red-900 inline-flex items-center"
                        title="Delete"
                      >
                        <Trash2 className="w-4 h-4 mr-1" />
                        Delete
                      </button>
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

export default Uploads;