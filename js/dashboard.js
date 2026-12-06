// Simulated live dashboard data
(function () {
    // Update last update time
    const lastUpdateEl = document.getElementById('lastUpdate');
    if (lastUpdateEl) {
        const now = new Date();
        lastUpdateEl.textContent = now.toLocaleTimeString('en-IN', {
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
    }

    // Days since sowing
    const daysEl = document.getElementById('daysSince');
    if (daysEl) {
        const sowing = new Date('2026-06-15');
        const today = new Date();
        const diff = Math.floor((today - sowing) / (1000 * 60 * 60 * 24));
        daysEl.textContent = diff > 0 ? `${diff} days` : 'Season upcoming';
    }

    // Generate sample 24h data
    const hours = [];
    const moisture = [];
    const temperature = [];
    const humidity = [];
    const light = [];

    for (let i = 23; i >= 0; i--) {
        const h = new Date();
        h.setHours(h.getHours() - i);
        hours.push(h.getHours().toString().padStart(2, '0') + ':00');

        // Simulated realistic variations
        moisture.push(38 + Math.sin(i / 4) * 8 + Math.random() * 4);
        temperature.push(24 + Math.sin((i - 6) / 5) * 6 + Math.random() * 1.5);
        humidity.push(55 + Math.cos(i / 5) * 15 + Math.random() * 5);
        light.push(Math.max(50, 200 + Math.sin((i - 6) / 4) * 600 + Math.random() * 80));
    }

    // Trends Chart
    const trendsCtx = document.getElementById('trendsChart');
    if (trendsCtx) {
        new Chart(trendsCtx, {
            type: 'line',
            data: {
                labels: hours,
                datasets: [
                    {
                        label: 'Soil Moisture (%)',
                        data: moisture,
                        borderColor: '#0ea5e9',
                        backgroundColor: 'rgba(14, 165, 233, 0.1)',
                        tension: 0.35,
                        fill: true,
                        pointRadius: 0,
                        borderWidth: 2
                    },
                    {
                        label: 'Temperature (\u00b0C)',
                        data: temperature,
                        borderColor: '#ef4444',
                        backgroundColor: 'rgba(239, 68, 68, 0.08)',
                        tension: 0.35,
                        fill: true,
                        pointRadius: 0,
                        borderWidth: 2
                    },
                    {
                        label: 'Humidity (%)',
                        data: humidity,
                        borderColor: '#a855f7',
                        backgroundColor: 'rgba(168, 85, 247, 0.08)',
                        tension: 0.35,
                        fill: true,
                        pointRadius: 0,
                        borderWidth: 2
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                interaction: { mode: 'index', intersect: false },
                plugins: {
                    legend: {
                        labels: { color: '#94a3b8', boxWidth: 12, padding: 16 }
                    },
                    tooltip: {
                        backgroundColor: '#1e293b',
                        titleColor: '#f1f5f9',
                        bodyColor: '#cbd5e1',
                        borderColor: '#334155',
                        borderWidth: 1
                    }
                },
                scales: {
                    x: {
                        ticks: { color: '#64748b', maxTicksLimit: 8 },
                        grid: { color: 'rgba(51, 65, 85, 0.4)' }
                    },
                    y: {
                        ticks: { color: '#64748b' },
                        grid: { color: 'rgba(51, 65, 85, 0.4)' }
                    }
                }
            }
        });
    }

    // Status Doughnut
    const statusCtx = document.getElementById('statusChart');
    if (statusCtx) {
        new Chart(statusCtx, {
            type: 'doughnut',
            data: {
                labels: ['Optimal', 'Warning', 'Critical'],
                datasets: [{
                    data: [3, 1, 0],
                    backgroundColor: ['#22c55e', '#f59e0b', '#ef4444'],
                    borderWidth: 0,
                    hoverOffset: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: '65%',
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: { color: '#94a3b8', padding: 16, boxWidth: 12 }
                    }
                }
            }
        });
    }
})();
