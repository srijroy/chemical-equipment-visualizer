import { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { dataService } from '../services/api';
import Loader from '../components/Loader';

export default function Preview() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchPreview = async () => {
      try {
        const res = await dataService.getPreview(id);
        setData(res.data);
      } catch (err) {
        alert("Failed to load preview or invalid ID");
        navigate('/uploads');
      } finally {
        setLoading(false);
      }
    };
    fetchPreview();
  }, [id, navigate]);

  if (loading) return <Loader />;

  const headers = data.length > 0 ? Object.keys(data[0]) : [];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Dataset Preview</h1>
          <p className="text-sm text-gray-500">Viewing Dataset ID: {id}</p>
        </div>
        <button 
          onClick={() => navigate('/uploads')} 
          className="bg-white border border-gray-300 text-gray-700 px-4 py-2 rounded-lg hover:bg-gray-50 transition-colors"
        >
          ← Back to Uploads
        </button>
      </div>

      <div className="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                {headers.map(h => (
                  <th key={h} className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {data.slice(0, 100).map((row, idx) => (
                <tr key={idx} className="hover:bg-gray-50">
                  {headers.map(h => (
                    <td key={`${idx}-${h}`} className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                      {row[h]}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="p-4 text-center text-xs text-gray-500 bg-gray-50 border-t border-gray-200">
          Previewing first 100 rows only
        </div>
      </div>
    </div>
  );
}