import { Bar } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

export default function Chart({ data, title }) {
  const options = {
    responsive: true,
    maintainAspectRatio: false, // Allows chart to fill container
    plugins: {
      legend: { position: 'top' },
      title: { display: !!title, text: title },
    },
  };

  return (
    <div className="h-full w-full min-h-[300px]">
      <Bar options={options} data={data} />
    </div>
  );
}