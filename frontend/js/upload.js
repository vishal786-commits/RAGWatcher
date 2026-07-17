// Upload page behaviour.
async function uploadFile() {
  const input = document.getElementById("file-input");
  const status = document.getElementById("upload-status");
  if (!input.files.length) {
    status.textContent = "Choose a file first.";
    return;
  }
  const form = new FormData();
  form.append("file", input.files[0]);
  status.textContent = "Uploading…";
  try {
    const res = await fetch("/api/upload", { method: "POST", body: form });
    if (res.status === 501) {
      status.textContent =
        "Ingestion is scaffolded but not implemented yet — the pipeline (parse → chunk → embed → store) will be wired next.";
      return;
    }
    const data = await res.json();
    status.textContent = `Accepted: ${JSON.stringify(data)}`;
  } catch (err) {
    status.textContent = `Error: ${err.message}`;
  }
}

function initUpload() {
  document.getElementById("upload-btn").addEventListener("click", uploadFile);
}

window.initUpload = initUpload;
