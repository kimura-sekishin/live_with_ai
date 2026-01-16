const startButton = document.getElementById('startButton');
const stopButton = document.getElementById('stopButton');
const videoElement = document.getElementById('video');

let ws;
let stream;
let recognition;

function setupWebSocket() {
    ws = new WebSocket("ws://localhost:8000/ws");

    ws.onopen = function() {
        console.log("WebSocket connection established");
        startButton.disabled = false;
    };

    ws.onmessage = function(event) {
        let messages = document.getElementById('messages');
        let message = document.createElement('li');
        let content = document.createTextNode(event.data);
        message.appendChild(content);
        messages.appendChild(message);
    };

    ws.onclose = function() {
        console.log("WebSocket connection closed. Retrying in 1 second.");
        // Simple retry mechanism
        setTimeout(setupWebSocket, 1000);
    };

    ws.onerror = function(err) {
        console.error("WebSocket error: ", err);
        ws.close();
    };
}


function setupSpeechRecognition() {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
        alert("Your browser does not support the Web Speech API. Please use Google Chrome.");
        return;
    }

    recognition = new SpeechRecognition();
    recognition.lang = 'ja-JP'; // Set language to Japanese
    recognition.interimResults = false; // We only want final results
    recognition.continuous = true; // Keep listening even after a pause

    recognition.onresult = (event) => {
        const transcript = event.results[event.results.length - 1][0].transcript.trim();
        console.log("Recognized:", transcript);
        if (ws && ws.readyState === WebSocket.OPEN) {
            ws.send(transcript);
        }
    };

    recognition.onerror = (event) => {
        console.error("Speech recognition error:", event.error);
    };

    recognition.onend = () => {
        // Restart recognition if it was stopped unintentionally
        if (stopButton.disabled === false) {
             console.log("Speech recognition ended, restarting...");
             recognition.start();
        }
    };
}


async function startStreaming() {
    try {
        stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: true });
        videoElement.srcObject = stream;

        if (recognition) {
            recognition.start();
            console.log("Speech recognition started.");
        }

        startButton.disabled = true;
        stopButton.disabled = false;

    } catch (error) {
        console.error("Error accessing media devices.", error);
        alert("Could not access camera and microphone. Please allow access and try again.");
    }
}

function stopStreaming() {
    if (recognition) {
        recognition.stop();
        console.log("Speech recognition stopped.");
    }
    if (stream) {
        stream.getTracks().forEach(track => track.stop());
    }
    videoElement.srcObject = null;
    startButton.disabled = false;
    stopButton.disabled = true;
}

// Initial setup
startButton.addEventListener('click', startStreaming);
stopButton.addEventListener('click', stopStreaming);

setupWebSocket();
setupSpeechRecognition();

