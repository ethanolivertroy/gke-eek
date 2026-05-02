async function refreshDocuments() {
  const response = await fetch("/api/documents");
  const documents = await response.json();
  const list = document.getElementById("documents");
  list.innerHTML = "";
  for (const document of documents) {
    const item = document.createElement("li");
    item.innerHTML = `<strong>${document.title}</strong> <span class="muted">${document.classification} · ${document.source}</span>`;
    list.appendChild(item);
  }
}

async function refreshAudit() {
  const response = await fetch("/api/audit");
  const audits = await response.json();
  const list = document.getElementById("audit-list");
  list.innerHTML = "";
  if (audits.length === 0) {
    const empty = document.createElement("li");
    empty.className = "muted";
    empty.textContent = "No tool activity yet.";
    list.appendChild(empty);
    return;
  }
  for (const audit of audits) {
    const item = document.createElement("li");
    item.innerHTML = `<strong>${audit.tool_name}</strong> <span class="muted">${audit.risk_level} risk · ${audit.output_summary}</span>`;
    list.appendChild(item);
  }
}

const chatForm = document.getElementById("chat-form");
if (chatForm) {
  chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const result = document.getElementById("chat-result");
    const message = document.getElementById("message").value;
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message}),
    });
    const payload = await response.json();
    result.textContent = `${payload.response}\n\nCitations: ${payload.citations.join(", ") || "none"}\nTools: ${payload.tools_used.join(", ") || "none"}\nRisk: ${payload.risk_summary}`;
    await refreshAudit();
  });
}

const documentForm = document.getElementById("document-form");
if (documentForm) {
  documentForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const formData = new FormData(documentForm);
    await fetch("/api/documents", {
      method: "POST",
      body: formData,
    });
    documentForm.reset();
    await refreshDocuments();
  });
}
