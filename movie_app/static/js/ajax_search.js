// AJAX поиск для HaslaFilms
document.addEventListener('DOMContentLoaded', function () {
    const searchInput = document.getElementById('search-input');
    const searchResults = document.getElementById('search-results');

    if (searchInput && searchResults) {
        let searchTimeout;

        searchInput.addEventListener('input', function () {
            clearTimeout(searchTimeout);
            const query = this.value.trim();

            if (query.length < 2) {
                searchResults.innerHTML = '';
                searchResults.style.display = 'none';
                return;
            }

            searchTimeout = setTimeout(() => {
                performSearch(query);
            }, 300);
        });

        function performSearch(query) {
            const xhr = new XMLHttpRequest();
            xhr.open('GET', `/ajax-search/?query=${encodeURIComponent(query)}`, true);

            xhr.onload = function () {
                if (xhr.status === 200) {
                    const response = JSON.parse(xhr.responseText);
                    displayResults(response.results);
                }
            };

            xhr.send();
        }

        function displayResults(results) {
            if (results.length === 0) {
                searchResults.innerHTML = '<div class="alert alert-warning m-2">Фильмы не найдены</div>';
                searchResults.style.display = 'block';
                return;
            }

            let html = '<div class="list-group">';
            results.forEach(movie => {
                html += `
                    <a href="/?query=${encodeURIComponent(movie.title)}" 
                       class="list-group-item list-group-item-action">
                        <strong>${movie.title}</strong> (${movie.year})<br>
                        <small>Режиссер: ${movie.director}</small>
                    </a>
                `;
            });
            html += '</div>';

            searchResults.innerHTML = html;
            searchResults.style.display = 'block';
        }

        // Скрываем результаты при клике вне области
        document.addEventListener('click', function (e) {
            if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
                searchResults.style.display = 'none';
            }
        });
    }
});