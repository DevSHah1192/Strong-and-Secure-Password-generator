const lengthSlider = document.getElementById("length");
const lenVal = document.getElementById("lenVal");

lengthSlider.oninput = () => {
    lenVal.textContent = lengthSlider.value;
};

function generate() {
    fetch("/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            length: lengthSlider.value,
            upper: document.getElementById("upper").checked,
            lower: document.getElementById("lower").checked,
            digits: document.getElementById("digits").checked,
            special: document.getElementById("special").checked
        })
    })
    .then(res => res.json())
    .then(data => {
        if (data.error) {
            document.getElementById("output").innerText = data.error;
        } else {
            document.getElementById("output").innerText = data.password;
        }
    });
}

function generate() {
    fetch("/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            length: lengthSlider.value,
            upper: document.getElementById("upper").checked,
            lower: document.getElementById("lower").checked,
            digits: document.getElementById("digits").checked,
            special: document.getElementById("special").checked
        })
    })
    .then(res => res.json())
    .then(data => {
        if (data.error) {
            output.innerText = data.error;
            return;
        }

        output.innerText = data.password;
        document.getElementById("strength").innerText =
            "Strength: " + data.strength;

        document.getElementById("crack").innerText =
            "Estimated crack time: " + data.crack_time;
    });
}

// 🔥 Copy button
function copyPassword() {
    const text = document.getElementById("output").innerText;
    navigator.clipboard.writeText(text);
    alert("Password Copied!");
}
