// SOCKET CONNECTION
const socket = io();

// NOISE SLIDER
const slider = document.getElementById("noise");
const noiseValue = document.getElementById("noiseValue");

slider.oninput = function () {
    noiseValue.innerText = this.value;
};

// GRAPH VARIABLE
let chart = null;


// SEND MESSAGE USING SOCKET
function sendMessage(){

    const message = document.getElementById("message").value;
    const noise = parseFloat(document.getElementById("noise").value);

    socket.emit("send_message", {
        message: message,
        noise: noise
    });

    // FORCE GRAPH LOAD
    loadGraph(message);

}


// RECEIVE MESSAGE FROM SERVER
socket.on("receive_message", function (data) {

    document.getElementById("result").innerText =
        "Decoded Message: " + data.decoded;

    loadGraph(data.original);
});


// LOAD GRAPH FROM API
async function loadGraph(message) {

    const response = await fetch("/api/error-graph?message=" + message);
    const data = await response.json();

    const snr = data.snr;
    const ber = data.ber;

    const ctx = document.getElementById("chart").getContext("2d");

    if (chart) {
        chart.destroy();
    }

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: snr,
            datasets: [{
                label: "BER vs SNR",
                data: ber,
                borderColor: "blue",
                backgroundColor: "rgba(0,0,255,0.2)",
                fill: true,
                tension: 0.4,
                pointRadius: 4
            }]
        },
        options: {
            responsive: false,
            animation: false,
            scales: {
                x: {
                    title: {
                        display: true,
                        text: "SNR"
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: "Bit Error Rate"
                    }
                }
            }
        }
    });

}