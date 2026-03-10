const topicInput = document.getElementById('topic-input');
const turnsInput = document.getElementById('turns-input'); // New input
const startBtn = document.getElementById('start-btn');
const topicDisplay = document.getElementById('topic-display');
const vectorContent = document.getElementById('vector-content');
const novaContent = document.getElementById('nova-content');
const tensionFill = document.getElementById('tension-fill');

let turnCount = 0;
let maxTurns = 15; // Default value, overridden on click

startBtn.addEventListener('click', async () => {
    const topic = topicInput.value || "Humanity vs Machines";
    topicDisplay.innerText = topic.toUpperCase();
    
    // Read custom turn limit, default to 15 if empty or invalid
    const requestedTurns = parseInt(turnsInput.value);
    maxTurns = (requestedTurns && requestedTurns > 0) ? requestedTurns : 15;
    
    vectorContent.innerHTML = "";
    novaContent.innerHTML = "";
    turnCount = 1;
    
    // Start the debate loop
    runDebate(topic, maxTurns);
});

async function runDebate(topic, limit) {
    while (turnCount <= limit) {
        let label = `${Math.ceil(turnCount/2)}. ${turnCount % 2 === 1 ? 'Point' : 'Counter'}`;
        await speak("vector", topic, turnCount, label);
        turnCount++;
        if (turnCount > limit) break;

        label = `${Math.ceil(turnCount/2)}. ${turnCount % 2 === 1 ? 'Point' : 'Counter'}`;
        await speak("nova", topic, turnCount, label);
        turnCount++;
        
        await new Promise(r => setTimeout(r, 1000));
    }
    
    // Final End message
    topicDisplay.innerText = "DEBATE CONCLUDED. ARENA CLOSED.";
}

async function speak(persona, topic, count, label) {
    const target = persona === "vector" ? vectorContent : novaContent;
    target.innerHTML += `<div class="msg-block"><strong>[${label}]</strong><br></div>`;
    const lastBlock = target.querySelector('.msg-block:last-child');
    
    // Get provider and API key
    const provider = document.getElementById('provider-select').value;
    const apiKey = document.getElementById('api-key-input').value;
    
    return new Promise((resolve) => {
        const url = `/debate/stream?topic=${encodeURIComponent(topic)}&persona=${persona}&turn_count=${count}&point_label=${encodeURIComponent(label)}&provider=${provider}&api_key=${encodeURIComponent(apiKey)}&rules=`;
        const ev = new EventSource(url);
        
        ev.onmessage = (event) => {
            const data = JSON.parse(event.data);
            if (data.content) {
                lastBlock.innerHTML += data.content;
                // Autoscroll
                target.scrollTop = target.scrollHeight;
            }
        };

        ev.onerror = () => {
            ev.close();
            resolve();
        };
    });
}
