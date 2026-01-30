function checkNews() {
    const article = document.getElementById("article").value;
    const resultDiv = document.getElementById("result");

    if (!article.trim()) {
        resultDiv.innerHTML = "⚠️ Please enter some text.";
        return;
    }

    resultDiv.innerHTML = "🔍 Analyzing...";

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ article: article })
    })
    .then(response => response.json())
    .then(data => {
        if (data.prediction === "REAL NEWS") {
            resultDiv.innerHTML = "✅ REAL NEWS";
            resultDiv.className = "real";
        } else {
            resultDiv.innerHTML = "❌ FAKE NEWS";
            resultDiv.className = "fake";
        }
    })
    .catch(error => {
        resultDiv.innerHTML = "⚠️ Error occurred!";
        console.error(error);
    });
}
