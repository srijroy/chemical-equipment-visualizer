export const formatNumber = (num) => {
  if (!num) return '0'
  return new Intl.NumberFormat('en-US', { maximumFractionDigits: 2 }).format(num)
}

export const formatDate = (date) => {
  return new Date(date).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  })
}

export const getChartColors = (count) => {
  const colors = [
    '#3b82f6', '#8b5cf6', '#ec4899', '#f59e0b', '#10b981',
    '#6366f1', '#f97316', '#14b8a6', '#ef4444', '#84cc16'
  ]
  return colors.slice(0, count)
}