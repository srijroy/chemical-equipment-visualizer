import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { dataAPI } from '../services/api'
import { motion } from 'framer-motion'
import { formatDate } from '../utils/helpers'
import Loader from '../components/Loader'
import { Eye, Trash2, Database, ChevronLeft, ChevronRight } from 'lucide-react'

const History = () => {
  const [uploads, setUploads] = useState([])
  const [loading, setLoading] = useState(true)
  const [currentPage, setCurrentPage] = useState(1)
  const [totalPages, setTotalPages] = useState(1)
  const navigate = useNavigate()

  useEffect(() => {
    fetchUploads()
  }, [currentPage])

  const fetchUploads = async () => {
    setLoading(true)
    try {
      const { data } = await dataAPI.getUploads(currentPage)
      setUploads(data.results || [])
      setTotalPages(Math.ceil(data.count / 10))
    } catch (error) {
      console.error('Error fetching uploads:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleDelete = async (id) => {
    if (!confirm('Are you sure you want to delete this dataset?')) return

    try {
      await dataAPI.deleteUpload(id)
      fetchUploads()
    } catch (error) {
      console.error('Error deleting upload:', error)
    }
  }

  if (loading) return <div className="flex items-center justify-center min-h-screen"><Loader /></div>

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-8 flex items-center justify-between"
      >
        <div>
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Upload History</h1>
          <p className="text-gray-600">View and manage your uploaded datasets</p>
        </div>
        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={() => navigate('/upload')}
          className="btn-primary"
        >
          Upload New Dataset
        </motion.button>
      </motion.div>

      {uploads.length === 0 ? (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="card p-12 text-center"
        >
          <Database className="w-16 h-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-xl font-semibold text-gray-900 mb-2">No datasets uploaded yet</h3>
          <p className="text-gray-600 mb-6">Start by uploading your first CSV dataset</p>
          <button onClick={() => navigate('/upload')} className="btn-primary">
            Upload Dataset
          </button>
        </motion.div>
      ) : (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="card overflow-hidden"
        >
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="text-left py-4 px-6 font-semibold text-gray-700">Filename</th>
                  <th className="text-left py-4 px-6 font-semibold text-gray-700">Records</th>
                  <th className="text-left py-4 px-6 font-semibold text-gray-700">Avg Flowrate</th>
                  <th className="text-left py-4 px-6 font-semibold text-gray-700">Avg Pressure</th>
                  <th className="text-left py-4 px-6 font-semibold text-gray-700">Uploaded</th>
                  <th className="text-right py-4 px-6 font-semibold text-gray-700">Actions</th>
                </tr>
              </thead>
              <tbody>
                {uploads.map((upload, idx) => (
                  <motion.tr
                    key={upload.id}
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: idx * 0.05 }}
                    className="border-t border-gray-100 hover:bg-gray-50"
                  >
                    <td className="py-4 px-6">
                      <span className="font-medium text-gray-900">{upload.filename}</span>
                    </td>
                    <td className="py-4 px-6 text-gray-700">{upload.total_records}</td>
                    <td className="py-4 px-6 text-gray-700">
                      {upload.avg_flowrate?.toFixed(2) || 'N/A'}
                    </td>
                    <td className="py-4 px-6 text-gray-700">
                      {upload.avg_pressure?.toFixed(2) || 'N/A'}
                    </td>
                    <td className="py-4 px-6 text-gray-700 text-sm">
                      {formatDate(upload.uploaded_at)}
                    </td>
                    <td className="py-4 px-6">
                      <div className="flex items-center justify-end space-x-2">
                        <motion.button
                          whileHover={{ scale: 1.1 }}
                          whileTap={{ scale: 0.9 }}
                          onClick={() => navigate(`/preview/${upload.id}`)}
                          className="p-2 text-blue-600 hover:bg-blue-50 rounded-lg transition-colors"
                          title="Preview"
                        >
                          <Eye className="w-5 h-5" />
                        </motion.button>
                        <motion.button
                          whileHover={{ scale: 1.1 }}
                          whileTap={{ scale: 0.9 }}
                          onClick={() => handleDelete(upload.id)}
                          className="p-2 text-red-600 hover:bg-red-50 rounded-lg transition-colors"
                          title="Delete"
                        >
                          <Trash2 className="w-5 h-5" />
                        </motion.button>
                      </div>
                    </td>
                  </motion.tr>
                ))}
              </tbody>
            </table>
          </div>

          {totalPages > 1 && (
            <div className="flex items-center justify-between px-6 py-4 border-t border-gray-100">
              <p className="text-sm text-gray-600">
                Page {currentPage} of {totalPages}
              </p>
              <div className="flex space-x-2">
                <button
                  onClick={() => setCurrentPage(p => Math.max(1, p - 1))}
                  disabled={currentPage === 1}
                  className="p-2 rounded-lg border border-gray-300 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  <ChevronLeft className="w-5 h-5" />
                </button>
                <button
                  onClick={() => setCurrentPage(p => Math.min(totalPages, p + 1))}
                  disabled={currentPage === totalPages}
                  className="p-2 rounded-lg border border-gray-300 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  <ChevronRight className="w-5 h-5" />
                </button>
              </div>
            </div>
          )}
        </motion.div>
      )}
    </div>
  )
}

export default History