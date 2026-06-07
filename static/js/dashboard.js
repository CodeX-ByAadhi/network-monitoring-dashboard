const resourceCtx = document.getElementById('resourceChart');
const networkCtx = document.getElementById('networkChart');

const resourceChart = new Chart(resourceCtx, {
  type: 'bar',
  data: {
    labels: ['CPU', 'RAM', 'Disk'],
    datasets: [{ label: 'Usage %', data: [initialStats.cpu_percent, initialStats.ram_percent, initialStats.disk_percent] }]
  },
  options: { responsive: true, scales: { y: { beginAtZero: true, max: 100 } } }
});

const networkChart = new Chart(networkCtx, {
  type: 'line',
  data: {
    labels: ['Sent', 'Received'],
    datasets: [{ label: 'Network Data (GB)', data: [initialStats.network_sent, initialStats.network_recv], tension: 0.35 }]
  },
  options: { responsive: true }
});

async function refreshStats() {
  try {
    const response = await fetch('/api/stats');
    const stats = await response.json();
    document.getElementById('cpuValue').innerText = stats.cpu_percent + '%';
    document.getElementById('ramValue').innerText = stats.ram_percent + '%';
    document.getElementById('diskValue').innerText = stats.disk_percent + '%';
    document.getElementById('netValue').innerText = stats.network_recv + ' GB';
    document.getElementById('checkedAt').innerText = stats.checked_at;
    resourceChart.data.datasets[0].data = [stats.cpu_percent, stats.ram_percent, stats.disk_percent];
    networkChart.data.datasets[0].data = [stats.network_sent, stats.network_recv];
    resourceChart.update();
    networkChart.update();
  } catch (error) {
    console.error('Unable to refresh stats', error);
  }
}

setInterval(refreshStats, 5000);
