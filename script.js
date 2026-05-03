// NOTE: ChatGPT was used to design and enhance this interface


document.getElementById("analyzeBtn").onclick = analyzePassword;
document.getElementById("generateBtn").onclick = generatePassword;

async function analyzePassword() {
    let pw = document.getElementById("passwordInput").value;

    let response = await fetch("/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ password: pw })
    });

    let data = await response.json();

    document.getElementById("strengthLabel").innerText = data.strength;
    document.getElementById("crackTime").innerText = data.crack_time;

    let percent = (data.score / 6) * 100;
    let bar = document.getElementById("strengthValue");

    // reset bar
    bar.style.transition = "none";
    bar.style.width = "0%";
    bar.style.background = "#e63946";

    // force reflow
    bar.offsetHeight;

    // animate to target
    bar.style.transition = "width 0.6s ease, background 0.6s ease";
    bar.style.width = percent + "%";

    if (percent < 30) bar.style.background = "#e63946";
    else if (percent < 70) bar.style.background = "#ffb703";
    else bar.style.background = "#2ea043";

    let sugBox = document.getElementById("suggestions");
    sugBox.innerHTML = "";
    for (let s of data.suggestions) {
        let li = document.createElement("li");
        li.innerText = s;
        sugBox.appendChild(li);
    }

    document.getElementById("patternWarning").innerText = data.pattern;

    let history = document.getElementById("history");
    let item = document.createElement("div");
    item.className = "history-item";
    item.innerHTML = `<strong>${pw}</strong> → ${data.strength}, ${data.crack_time}`;
    history.prepend(item);
}

function generatePassword() {
    const chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()";
    let pw = "";
    for (let i = 0; i < 16; i++) pw += chars[Math.floor(Math.random() * chars.length)];
    document.getElementById("generatedPassword").value = pw;
}

