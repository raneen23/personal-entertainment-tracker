/* ==============================
   WATCHDECK - DASHBOARD CHARTS
================================= */

// Monthly Activity Chart

const monthlyCanvas = document.getElementById("monthlyActivityChart");

if (monthlyCanvas) {

    new Chart(monthlyCanvas, {
        type: "line",

        data: {
            labels: [
                "Jan", "Feb", "Mar", "Apr",
                "May", "Jun", "Jul", "Aug",
                "Sep", "Oct", "Nov", "Dec"
            ],

            datasets: [{
                label: "Titles Watched",

               data: JSON.parse(
    document.getElementById('monthlyActivityChart').dataset.activity
),

                borderColor: "#9875f5",
                backgroundColor: "rgba(152, 117, 245, 0.12)",

                borderWidth: 3,
                tension: 0.4,
                fill: true,

                pointBackgroundColor: "#9875f5",
                pointRadius: 4,
                pointHoverRadius: 7
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    display: false
                }
            },

            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        color: "#a19eae"
                    }
                },

                y: {
                    beginAtZero: true,
                    ticks: {
                        precision: 0,
                        color: "#a19eae"
                    },
                    grid: {
                        color: "rgba(255,255,255,0.05)"
                    }
                }
            }
        }
    });

}


// Content Distribution Chart

const distributionCanvas = document.getElementById("contentDistributionChart");

if (distributionCanvas) {

    new Chart(distributionCanvas, {
        type: "doughnut",

        data: {
            labels: ["Movies", "TV Shows", "Anime"],

            datasets: [{
                data: [
    Number(document.getElementById('contentDistributionChart').dataset.movies),
    Number(document.getElementById('contentDistributionChart').dataset.tvShows),
    Number(document.getElementById('contentDistributionChart').dataset.anime)
],

                backgroundColor: [
                    "#9875f5",
                    "#55c99a",
                    "#65a9f5"
                ],

                borderWidth: 0,
                hoverOffset: 8
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            cutout: "72%",

            plugins: {
                legend: {
                    position: "bottom",

                    labels: {
                        color: "#a19eae",
                        padding: 20,
                        usePointStyle: true,
                        pointStyle: "circle"
                    }
                }
            }
        }
    });

}