export function clearAll() {
    const resultsContainer = document.getElementById('result');
    const clearAllButton = resultsContainer.querySelector('.result-header button');
    
    clearAllButton.addEventListener('click', function() {
       
        const allResults = resultsContainer.querySelectorAll('.result-content:not(.template)');
        
        
        allResults.forEach(result => {
            result.remove();
        });
        
        
        resultsContainer.classList.add('hidden_divresult');
    });
}