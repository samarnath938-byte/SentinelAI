async function scanURL() {

const urlInput = document.getElementById("url");

const result = document.getElementById("result");

const scanButton = document.getElementById("scanButton");

const url = urlInput.value.trim();

if (!url) {

result.textContent = "Please enter a website URL.";

return;

}

result.textContent = "Scanning website...";

scanButton.disabled = true;

scanButton.textContent = "Scanning...";

try {

const response = await fetch("/scan", {

method: "POST",

headers: {

"Content-Type": "application/json"

},

body: JSON.stringify({ url: url })

});

const data = await response.json();

if (!response.ok) {

throw new Error(data.detail || "Scanning failed.");

}

result.innerHTML = `

<h3>${data.status}</h3>

<p>Risk Score: ${data.risk_score}/100</p>

<p>Reasons: ${(data.reasons || []).join(", ")}</p>

`;

} catch (error) {

result.textContent = "Error: " + error.message;

} finally {

scanButton.disabled = false;

scanButton.textContent = "Scan URL";

}

}
