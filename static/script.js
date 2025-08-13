document.getElementById("startBtn").addEventListener("click", () => {
    fetch("/start")
        .then(res => res.text())
        .then(msg => {
            document.getElementById("status").innerText = msg;
        });
});

document.getElementById("stopBtn").addEventListener("click", () => {
    fetch("/stop")
        .then(res => res.text())
        .then(msg => {
            document.getElementById("status").innerText = msg;
        });
});
