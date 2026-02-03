import { Link, useNavigate, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const isActive = (path) => location.pathname === path ? 'text-blue-600 font-bold border-b-2 border-blue-600' : 'text-gray-600 hover:text-blue-600';

  return (
    <nav className="bg-white shadow-sm border-b border-gray-200 px-6 py-4">
      <div className="flex justify-between items-center max-w-7xl mx-auto">
        <div className="flex items-center space-x-8">
          <div className="text-xl font-bold text-gray-800 tracking-tight">
            ChemVisualizer
          </div>
          <div className="hidden md:flex space-x-6">
            <Link to="/" className={isActive('/')}>Dashboard</Link>
            <Link to="/uploads" className={isActive('/uploads')}>Data Uploads</Link>
          </div>
        </div>

        <div className="flex items-center space-x-4">
          <span className="text-sm text-gray-500 hidden sm:block">
            {user?.username}
          </span>
          <button 
            onClick={handleLogout}
            className="bg-red-50 text-red-600 px-4 py-2 rounded-md text-sm font-medium hover:bg-red-100 transition-colors"
          >
            Logout
          </button>
        </div>
      </div>
    </nav>
  );
}