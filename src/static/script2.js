let now = new Date();
let monthTotal = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
let transactionTotal = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
let dailyAverage = 0;
let monthNumber = now.getMonth();
let yearNumber = now.getUTCFullYear();
let months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
fetch('/api/expenses')
    .then(response => response.json())
    .then(expenses => {
        const categoryTotals = new Map();
        for(const expense of expenses){
            const expenseDate = new Date(expense[3]);

            if(expenseDate.getUTCFullYear() === yearNumber){
                monthTotal[expenseDate.getUTCMonth()] += expense[1];
                transactionTotal[expenseDate.getUTCMonth()] += 1;
                if (expenseDate.getUTCMonth() === monthNumber) {
                    const category = expense[2];
                    categoryTotals.set(category, (categoryTotals.get(category) || 0) + expense[1]);
                }
            }
        }
        const currentDateElement = document.getElementById('current-date');
        currentDateElement.textContent = now.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' });
        monthTotal = monthTotal.map(total => total / 100);
        dailyAverage = monthTotal[monthNumber] / now.getDate();
        const monthTotalElement = document.getElementById('month-total');
        const transactionTotalElement = document.getElementById('transaction-total');
        const dailyAverageElement = document.getElementById('daily-average');
        monthTotalElement.textContent = '$' + monthTotal[monthNumber].toFixed(2);
        transactionTotalElement.textContent = transactionTotal[monthNumber];
        dailyAverageElement.textContent = '$' + dailyAverage.toFixed(2);
        const monthYearElement = document.getElementById('month-year');
        monthYearElement.textContent = now.toLocaleString('default', { month: 'long', year: 'numeric' });
        updateCategoryChart(categoryTotals);
        updateMonthlyChart(monthTotal.slice(0, monthNumber + 1), months.slice(0, monthNumber + 1));
        const recentExpenses = [...expenses].sort((a, b) => new Date(b[3]) - new Date(a[3])).slice(0, 3);
        const rows = document.querySelectorAll('.recent li');
        for (let i = 0; i < recentExpenses.length; i++) {
            const expense = recentExpenses[i];
            const expenseDate = new Date(expense[3]);
            const expenseDateString = expenseDate.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
            const expenseAmount = (expense[1] / 100).toFixed(2);
            const expenseCategory = expense[2];
            const expenseDescription = expense[4];
            const descriptionElement = document.getElementById(`description-${i + 1}`);
            const categoryElement = document.getElementById(`category-${i + 1}`);
            const dateElement = document.getElementById(`date-${i + 1}`);
            const amountElement = document.getElementById(`amount-${i + 1}`);
            if (expenseDescription) {
                descriptionElement.textContent = expenseDescription;
            } else {
                descriptionElement.textContent = expenseCategory;
            }
            if (expenseCategory && expenseDescription) {
                categoryElement.textContent = expenseCategory;
            }
            dateElement.textContent = expenseDateString;
            amountElement.textContent = `$${expenseAmount}`;
        }
        for (let i = recentExpenses.length; i < rows.length; i++) {
            rows[i].hidden = true;
        }
    })

function updateCategoryChart(categoryTotals) {
    const ctx = document.getElementById("top-categories-chart");
    const topThree = Array.from(categoryTotals)
        .sort((a, b) => b[1] - a[1])
        .slice(0, 3);

    if (!topThree.length) {
        const message = document.createElement('p');
        message.textContent = 'No expenses this month.';
        ctx.replaceWith(message);
        return;
    }

    const categories = topThree.map(([category]) => category);
    const totals = topThree.map(([, cents]) => cents / 100);
    drawSpendingChart(ctx, totals, categories, 'y');
}

function updateMonthlyChart(data, months) {
    const ctx = document.getElementById("monthly-spending-chart");
    drawSpendingChart(ctx, data, months, 'x');
}

function drawSpendingChart(ctx, data, labels, indexAxis) {
    const horizontal = indexAxis === 'y';
    const valueAxis = horizontal ? 'x' : 'y';
    const currency = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
    const ticks = new Intl.NumberFormat('en-US', { notation: 'compact', maximumFractionDigits: 2 });
    ctx.setAttribute('aria-label', labels.map((label, i) => label + ': ' + currency.format(data[i])).join(', '));

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels,
            datasets: [{
                label: 'Spending',
                data,
                backgroundColor: horizontal
                    ? ['#88e4c2', '#60bfa9', '#479e90']
                    : labels.map((_, i) => i === monthNumber ? '#88e4c2' : '#479e90'),
                hoverBackgroundColor: '#b2f5dc',
                borderRadius: 6,
                maxBarThickness: 38,
                categoryPercentage: 0.85
            }]
        },
        options: {
            indexAxis,
            maintainAspectRatio: false,
            animation: { duration: matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 450 },
            interaction: { mode: 'index', axis: indexAxis, intersect: false },
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: '#0e131b',
                    borderColor: '#354254',
                    borderWidth: 1,
                    padding: 12,
                    displayColors: false,
                    titleColor: '#a6afbd',
                    bodyColor: '#88e4c2',
                    bodyFont: { size: 15, weight: 'bold' },
                    callbacks: {
                        title: items => horizontal ? items[0].label : items[0].label + ' ' + yearNumber,
                        label: item => currency.format(item.parsed[valueAxis])
                    }
                }
            },
            scales: {
                [indexAxis]: {
                    grid: { display: false },
                    border: { display: false },
                    ticks: { color: '#a6afbd', maxRotation: 0, autoSkipPadding: 8 }
                },
                [valueAxis]: {
                    beginAtZero: true,
                    border: { display: false },
                    grid: { color: '#29313d', drawTicks: false },
                    ticks: {
                        color: '#a6afbd',
                        padding: 8,
                        maxTicksLimit: horizontal ? 4 : 6,
                        callback: value => '$' + ticks.format(value)
                    }
                }
            }
        }
    });
}
