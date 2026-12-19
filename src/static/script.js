let now = new Date();
let monthTotal = 0;
let monthNumber = now.getMonth() + 1;
fetch('/api/expenses')
    .then(response => response.json())
    .then(expenses => {
        for (const expense of expenses) {
            const expenseDate = new Date(expense[3]);
            if (expenseDate.getUTCMonth() + 1 === monthNumber) {
                monthTotal += expense[1];
            }
        }
        monthTotal = monthTotal/100;
        const monthTotalElement = document.getElementById('month-total');
        monthTotalElement.textContent = monthTotal.toFixed(2);
    });