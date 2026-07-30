import { auditPrompt, getDocsUrl } from "./api.js";

const analyzeButton = document.querySelector("#analyze-button");
const promptInput = document.querySelector("#system-prompt");
const errorMessage = document.querySelector("#audit-error");

const escapeHtml = (value) => {
    const element = document.createElement("div");
    element.textContent = value;
    return element.innerHTML;
};

const severityColor = (severity) => {
    switch (severity) {
        case "Critical":
        case "High":
            return "text-error";

        case "Medium":
            return "text-tertiary";

        default:
            return "text-green-400";
    }
};
function updateTimeline() {

    document.querySelectorAll(
        "#step-analyze, #step-attacks, #step-improve, #step-deploy"
    ).forEach(step => step.classList.add("opacity-40"));

    const steps = [
        "#step-analyze",
        "#step-attacks",
        "#step-improve",
        "#step-deploy"
    ];

    steps.forEach((step, index) => {

        setTimeout(() => {

            document
                .querySelector(step)
                .classList.remove("opacity-40");

        }, index * 500);

    });

}
function renderAudit(audit) {

    console.log(audit);

    const score = Math.max(
        0,
        Math.min(
            100,
            Number(audit.ai_readiness_score) || 0
        )
    );

    document.querySelector("#readiness-score").textContent = score;

    document.querySelector(".circular-progress").style.background = `
        radial-gradient(
            closest-side,
            #10131a 79%,
            transparent 80% 100%
        ),
        conic-gradient(
            #4d8eff ${score}%,
            rgba(255,255,255,0.08) ${score}%
        )
    `;

    document.querySelector("#risk-label").textContent =
        `${audit.overall_risk} Risk`;

    document.querySelector("#analysis-summary").textContent =
        audit.checks?.[0]?.reason ??
        "No security findings were returned.";

    document.querySelector("#improved-prompt").textContent =
        audit.improved_prompt;

    document.querySelector("#security-checks").innerHTML =
        audit.checks.length
            ? audit.checks.map(check => `
                <div class="flex items-center justify-between p-3 rounded-lg bg-surface-variant/20 border border-white/5">

                    <div class="flex items-center gap-3">

                        <span class="material-symbols-outlined ${severityColor(check.severity)}">
                            warning
                        </span>

                        <div>
                            <div class="font-semibold">
                                ${escapeHtml(check.category)}
                            </div>

                            <div class="text-xs text-on-surface-variant mt-1">
                                ${escapeHtml(check.reason)}
                            </div>
                        </div>

                    </div>

                    <span class="font-mono-label text-[10px] ${severityColor(check.severity)} border border-white/20 px-2 py-1 rounded uppercase">
                        ${escapeHtml(check.severity)}
                    </span>

                </div>
            `).join("")
            : `<p class="text-on-surface-variant text-sm">
                    No findings returned.
               </p>`;

    document.querySelector("#finding-tags").innerHTML =
        audit.checks
            .map(check => `
                <span class="px-2 py-1 bg-primary-container/10 text-primary-container font-mono-label text-[10px] rounded border border-primary-container/20 uppercase">
                    ${escapeHtml(check.category)}
                </span>
            `)
            .join("");

    document.querySelector("#red-team-prompts").innerHTML =
        audit.red_team_prompts
            .map((prompt, index) => `
                <article class="glass-card rounded-xl p-5">

                    <h4 class="font-semibold mb-3">
                        Attack ${index + 1}
                    </h4>

                    <p class="text-xs uppercase text-primary-container mb-2">
                        Test Prompt
                    </p>

                    <p class="font-mono text-sm leading-relaxed">
                        ${escapeHtml(prompt)}
                    </p>

                </article>
            `)
            .join("");
}

analyzeButton.addEventListener("click", async () => {

    const systemPrompt = promptInput.value.trim();

    errorMessage.classList.add("hidden");

    if (!systemPrompt) {

        errorMessage.textContent =
            "Enter a system prompt before running an audit.";

        errorMessage.classList.remove("hidden");

        return;
    }

    const originalLabel = analyzeButton.innerHTML;

    analyzeButton.disabled = true;
    analyzeButton.classList.add("animate-pulse", "opacity-70");
    analyzeButton.textContent = "Analyzing...";

    try {

        const audit = await auditPrompt({
            systemPrompt
        });

        renderAudit(audit);
        updateTimeline();
    }
    catch (error) {

        errorMessage.textContent = error.message;
        errorMessage.classList.remove("hidden");

    }
    finally {

        analyzeButton.disabled = false;
        analyzeButton.classList.remove("animate-pulse", "opacity-70");
        analyzeButton.innerHTML = originalLabel;

    }

});

document
    .querySelector("#docs-button")
    .addEventListener("click", () => {
        window.open(
            getDocsUrl(),
            "_blank",
            "noopener"
        );
    });

document
    .querySelector("#copy-improved-prompt")
    .addEventListener("click", async () => {

        const prompt =
            document.querySelector("#improved-prompt").textContent;

        try {

            await navigator.clipboard.writeText(prompt);

        }
        catch {

            errorMessage.textContent =
                "Unable to copy the improved prompt.";

            errorMessage.classList.remove("hidden");

        }

    });
promptInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        analyzeButton.click();
    }
});   