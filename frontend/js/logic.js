const computingSection = document.getElementById('ComputingSection');
const inputPair = document.getElementById('inputPair');

computingSection.addEventListener('input', (event) => {
    // Проверяем, что изменился именно input
    if (event.target.tagName === 'INPUT') {
        const allPairs = computingSection.querySelectorAll('#inputPair');
        const lastPair = allPairs[allPairs.length - 1];

        // Если пользователь вводит текст в последний input и он не пустой
        if (event.target.value.trim() !== '' && event.target === lastPair.querySelector('input')) {
            const newPair = lastPair.cloneNode(true);
            newPair.querySelector('input').value = '';
            newPair.querySelector('select').value = '';
            computingSection.appendChild(newPair);
        }
    }
});