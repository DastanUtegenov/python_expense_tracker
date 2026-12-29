let now = new Date();
let monthTotal = 0;
let monthNumber = now.getMonth() + 1;
fetch('/api/expenses')
    .then(response => response.json())
    .then(expenses => {
        for (const expense of expenses) {
            const expenseDate = new Date(expense[3]);
            if (expenseDate.getUTCMonth() + 1 === monthNumber && expenseDate.getUTCFullYear() === now.getUTCFullYear()) {
                monthTotal += expense[1];
            }
        }
        monthTotal = monthTotal / 100;
        const monthTotalElement = document.getElementById('month-total');
        monthTotalElement.textContent = `$${monthTotal.toFixed(2)}`;
        const monthYearElement = document.getElementById('month-year');
        monthYearElement.textContent = now.toLocaleString('default', { month: 'long', year: 'numeric' });
        const categoryButtons = document.querySelectorAll('.chips button');
        let searchTerm = '';
        categoryButtons.forEach(button => {
            button.addEventListener('click', () => {
                categoryButtons.forEach(btn => btn.setAttribute('aria-pressed', 'false'));
                button.setAttribute('aria-pressed', 'true');
                filterExpenses(expenses, button.textContent, searchTerm, dateFrom.value, dateTo.value);
            });
        });
        const searchButton = document.getElementById('search-button')
        const searchInput = document.getElementById('search-input')
        const searchWrapper = document.querySelector('.search-wrapper')
        
        searchButton.addEventListener("click", () => {
            searchInput.hidden = !searchInput.hidden
            searchInput.focus()
        })
        document.addEventListener("click", (event) => {
            if (!searchWrapper.contains(event.target) && !searchInput.value) {
                searchInput.hidden = true;
            }
        });
        searchInput.addEventListener("input", () => {
            searchTerm = searchInput.value.toLowerCase();
            filterExpenses(expenses, document.querySelector('.chips button[aria-pressed="true"]').textContent, searchTerm, dateFrom.value, dateTo.value);
        });
        const dateButton = document.getElementById('date-button');
        const dateDropdown = document.getElementById('date-dropdown');
        const dateFrom = document.getElementById('date-from');
        const dateTo = document.getElementById('date-to');
        const dateWrapper = document.querySelector('.date-wrapper');
        dateButton.addEventListener("click", () => {
            dateDropdown.hidden = !dateDropdown.hidden;
        });
        document.addEventListener('click', (event) => {
            if(!dateWrapper.contains(event.target)) {
                dateDropdown.hidden = true;
            }
        });
        dateDropdown.addEventListener("input", () => {
            filterExpenses(expenses, document.querySelector('.chips button[aria-pressed="true"]').textContent, searchTerm, dateFrom.value, dateTo.value);
        });
        dateDropdown.addEventListener("reset", () => {
            filterExpenses(expenses, document.querySelector('.chips button[aria-pressed="true"]').textContent, searchTerm, '', '');
        });
    });

function filterExpenses(expenses, category, searchTerm, dateFrom, dateTo) {
    for(const expense of expenses) {
        const expenseElement = document.getElementById(`expense-${expense[0]}`);
        const matchesCategory = category === 'All expenses' || expense[2] === category;
        const matchesSearch = expense[4].toLowerCase().includes(searchTerm) || expense[2].toLowerCase().includes(searchTerm);
        const matchesDate = (!dateFrom || expense[3] >= dateFrom) && (!dateTo || expense[3] <= dateTo);
        if (matchesCategory && matchesSearch && matchesDate) {
            expenseElement.style.display = '';
        } else {
            expenseElement.style.display = 'none';
        }
    }
    const dayBlocks = document.querySelectorAll('.day');
    dayBlocks.forEach(block => {
        const transactionsDay = block.querySelectorAll('.transaction');
        const hasExpense = Array.from(transactionsDay).some(transaction => transaction.style.display !== 'none');
        if(!hasExpense ){
            block.style.display = 'none'
        } else {
            block.style.display = ''
        }
    })
}
