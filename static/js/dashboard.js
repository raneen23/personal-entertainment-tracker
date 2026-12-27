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
// Library Search, Filters and Sorting

const librarySearch = document.getElementById('librarySearch');
const contentTypeFilter = document.getElementById('contentTypeFilter');
const statusFilter = document.getElementById('statusFilter');
const librarySort = document.getElementById('librarySort');

function filterLibrary() {

    const searchValue = librarySearch.value.toLowerCase();
    const selectedType = contentTypeFilter.value;
    const selectedStatus = statusFilter.value;

    const libraryCards = document.querySelectorAll('.library-card');

    libraryCards.forEach(card => {

        const cardText = card.textContent.toLowerCase();

        const contentType = card.querySelector('.library-meta')
            .textContent.toLowerCase();

        const status = card.querySelector('.status-badge')
            .textContent.toLowerCase().trim();

        const matchesSearch = cardText.includes(searchValue);

        const matchesType =
            selectedType === 'all' ||
            contentType.includes(selectedType);

        const matchesStatus =
            selectedStatus === 'all' ||
            status === selectedStatus;

        card.style.display =
            matchesSearch && matchesType && matchesStatus ? '' : 'none';

    });

}

function sortLibrary() {

    const libraryGrid = document.querySelector('.library-grid');
    const cards = Array.from(
        libraryGrid.querySelectorAll('.library-card')
    );

    const sortValue = librarySort.value;

    cards.sort((a, b) => {

        if (sortValue === 'title') {
            return a.dataset.title.localeCompare(b.dataset.title);
        }

        if (sortValue === 'rating') {
            return Number(b.dataset.rating) - Number(a.dataset.rating);
        }

        if (sortValue === 'oldest') {
            return new Date(a.dataset.date) - new Date(b.dataset.date);
        }

        return new Date(b.dataset.date) - new Date(a.dataset.date);

    });

    cards.forEach(card => libraryGrid.appendChild(card));

}

if (librarySearch && contentTypeFilter && statusFilter && librarySort) {

    librarySearch.addEventListener('input', filterLibrary);
    contentTypeFilter.addEventListener('change', filterLibrary);
    statusFilter.addEventListener('change', filterLibrary);
    librarySort.addEventListener('change', sortLibrary);

}