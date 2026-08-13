let emailResult = null;
let urlResult = null;


// ===============================
// GET ELEMENTS
// ===============================

const scanBtn = document.getElementById("scanBtn");
const scanUrlBtn = document.getElementById("scanUrlBtn");

const prediction = document.getElementById("prediction");
const urlResultDisplay = document.getElementById("urlResult");
const urlReport = document.getElementById("urlReport");
const overallRisk = document.getElementById("overallRisk");


// ===============================
// EMAIL ANALYSIS
// ===============================

scanBtn.addEventListener("click", async function () {

    const subject =
        document.getElementById("subject").value.trim();

    const body =
        document.getElementById("body").value.trim();


    if (!subject && !body) {

        prediction.textContent =
            "Please enter an email subject or body.";

        return;
    }


    prediction.textContent =
        "Analyzing email...";

    scanBtn.disabled = true;


    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                subject: subject,
                body: body
            })

        });


        if (!response.ok) {
            throw new Error(
                "Server error: " + response.status
            );
        }


        const data = await response.json();

        console.log("Email response:", data);


        emailResult = data.prediction;


        if (data.prediction === "Phishing") {

            prediction.innerHTML = `
                <span class="risk-high">
                    ⚠️ Phishing Email
                </span>
            `;

        } else {

            prediction.innerHTML = `
                <span class="risk-safe">
                    ✅ Safe Email
                </span>
            `;

        }


        calculateOverallRisk();


    } catch (error) {

        console.error("Email error:", error);

        prediction.textContent =
            "Unable to analyze email.";

    }


    finally {

        scanBtn.disabled = false;

    }

});


// ===============================
// URL ANALYSIS
// ===============================

scanUrlBtn.addEventListener("click", async function () {

    const url =
        document.getElementById("url").value.trim();


    if (!url) {

        urlResultDisplay.textContent =
            "Please enter a URL.";

        return;
    }


    urlResultDisplay.textContent =
        "Scanning URL...";

    scanUrlBtn.disabled = true;


    try {

        const response = await fetch("/scan-url", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                url: url
            })

        });


        if (!response.ok) {

            throw new Error(
                "Server error: " + response.status
            );

        }


        const data = await response.json();

        console.log("URL response:", data);


        urlResult = data;


        // Determine risk CSS class

        let riskClass = "risk-safe";


        if (data.risk === "Medium") {
            riskClass = "risk-medium";
        }


        if (data.risk === "High") {
            riskClass = "risk-high";
        }


        // Build reasons

        let reasonsText = "";


        if (
            data.reasons &&
            data.reasons.length > 0
        ) {

            reasonsText = data.reasons
                .map(reason => `⚠️ ${reason}`)
                .join("<br>");

        } else {

            reasonsText =
                "✅ No suspicious characteristics detected.";

        }


        // Display URL result

        urlResultDisplay.innerHTML = `

            <span class="${riskClass}">
                Risk: ${data.risk}
            </span>

            <br>

            <span class="score">
                Score: ${data.score}
            </span>

            <br><br>

            ${reasonsText}

        `;


        // Display in security report

        urlReport.innerHTML = `

            <span class="${riskClass}">
                Risk: ${data.risk}
            </span>

            <br>

            <span class="score">
                Score: ${data.score}
            </span>

            <br><br>

            ${reasonsText}

        `;


        calculateOverallRisk();


    } catch (error) {

        console.error("URL error:", error);

        urlResultDisplay.textContent =
            "Unable to scan URL.";

    }


    finally {

        scanUrlBtn.disabled = false;

    }

});


// ===============================
// OVERALL RISK
// ===============================

function calculateOverallRisk() {

    if (!emailResult && !urlResult) {

        overallRisk.textContent =
            "Waiting for analysis...";

        return;
    }


    let risk = "Low";


    // Email result

    if (emailResult === "Phishing") {
        risk = "High";
    }


    // URL result

    if (urlResult) {

        if (urlResult.risk === "High") {

            risk = "High";

        }

        else if (
            urlResult.risk === "Medium" &&
            risk === "Low"
        ) {

            risk = "Medium";

        }

    }


    // Display overall result

    if (risk === "High") {

        overallRisk.innerHTML = `
            <span class="risk-high">
                🔴 HIGH RISK
            </span>
        `;

    }

    else if (risk === "Medium") {

        overallRisk.innerHTML = `
            <span class="risk-medium">
                🟠 MEDIUM RISK
            </span>
        `;

    }

    else {

        overallRisk.innerHTML = `
            <span class="risk-safe">
                🟢 LOW RISK
            </span>
        `;

    }

}