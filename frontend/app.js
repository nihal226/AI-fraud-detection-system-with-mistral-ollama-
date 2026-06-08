const form = document.getElementById("transaction-form");
const result = document.getElementById("result");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const payload = {
        amount: parseFloat(document.getElementById("amount").value),
        merchant: document.getElementById("merchant").value,
        time: document.getElementById("time").value,
    };

    result.innerHTML = "<p>Analyzing transaction...</p>";

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/api/check-transaction",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify(payload),
            }
        );

        const data = await response.json();

        result.innerHTML = `
            <h2>Transaction Analysis</h2>

            <p><strong>Status:</strong> ${data.status}</p>

            <p><strong>Risk Level:</strong> ${data.risk}</p>

            <p><strong>Risk Score:</strong> ${data.risk_score}</p>

            <h3>Triggered Rules</h3>
            <ul>
                ${
                    data.rules_triggered && data.rules_triggered.length > 0
                        ? data.rules_triggered
                              .map(rule => `<li>${rule}</li>`)
                              .join("")
                        : "<li>No rules triggered</li>"
                }
            </ul>

            <h3>AI Analysis</h3>
            <p>${data.llm_reason}</p>

            <hr>

            <h3>Transaction Details</h3>
            <p><strong>Amount:</strong> ₹${data.data.amount}</p>
            <p><strong>Merchant:</strong> ${data.data.merchant}</p>
            <p><strong>Time:</strong> ${data.data.time}</p>
        `;
    } catch (error) {
        result.innerHTML = `
            <h3>Error</h3>
            <p>${error.message}</p>
        `;
    }
});