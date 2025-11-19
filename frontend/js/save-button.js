const STORE_URL = 'http://localhost:5006';

export function setupSaveButtons() {
    document.addEventListener('click', function(event) {
        if (event.target.classList.contains('button-save')) {
            const resultBlock = event.target.closest('.result-content');
            const span = resultBlock.querySelector('span');
            const expression = span.textContent;
            
            saveExpression(expression, event.target);
        }
    });
}

function saveExpression(expression, saveButton) {
    fetch(`${STORE_URL}/storeOperation`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            expression: expression
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        saveButton.disabled = true;
        loadSavedExpressions();
    })
    .catch(error => {
        console.error('Error while saving:', error);
    });
}

export function loadSavedExpressions() {
    fetch(`${STORE_URL}/get_history`)
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        updateRightPanel(data);
    })
    .catch(error => {
        console.error('Error while get expression:', error);
    });
}

function updateRightPanel(responseData) {
    const rightPanel = document.querySelector('.container .box:nth-child(3)');
    
    
    const expressionsList = document.createElement('div');
    expressionsList.className = 'saved-expressions-list';
    
    if (responseData.status === 'empty') {
        const emptyMessage = document.createElement('div');
        emptyMessage.className = 'saved-expression';
        emptyMessage.textContent = 'No saved expressions yet';
        expressionsList.appendChild(emptyMessage);
    } 
    else {
        const expressions = Object.values(responseData);
        
        expressions.forEach(expressionText => {
            const exprElement = document.createElement('div');
            exprElement.className = 'saved-expression';
            exprElement.textContent = expressionText;
            expressionsList.appendChild(exprElement);
        });
    }
    
    rightPanel.appendChild(expressionsList);
}