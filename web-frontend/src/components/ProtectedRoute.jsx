import { Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function ProtectedRoute({ children }) {
  const { user, loading } = useAuth();
  
  // Wait for auth check to finish before redirecting
  if (loading) return null; 
  
  if (!user) return <Navigate to="/login" replace />;
  return children;
}