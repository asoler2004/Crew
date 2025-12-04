// Form submission and UI functionality
document.addEventListener('DOMContentLoaded', function () {
  const toneButtons = document.querySelectorAll(".tone-grid button");
  const toneInput = document.getElementById("tone");
  const form = document.getElementById("postForm");
  const submitBtn = document.getElementById("submitBtn");
  const errorMsg = document.getElementById("errorMsg");
  const outputSection = document.getElementById("outputSection");
  const platformBadge = document.getElementById("platformBadge");
  const contentText = document.getElementById("contentText");
  const hashtagsText = document.getElementById("hashtagsText");
  const rawJson = document.getElementById("rawJson");
  const previewImage = document.getElementById("previewImage");
  const statusMessage = document.getElementById("statusMessage");

  function showMessage(message, type) {
    statusMessage.textContent = message;
    statusMessage.className = `status-message ${type}`;

    if (type === 'loading') {
      statusMessage.innerHTML = `<span class="spinner"></span>${message}`;
    }
    statusMessage.style.display = 'block';
  }

  // Make showMessage globally available for supabase-handler.js
  window.showMessage = showMessage;

  // Tone button functionality
  toneButtons.forEach(btn => {
    btn.addEventListener("click", () => {
      const tone = btn.getAttribute("data-tone");
      toneInput.value = tone;
      toneButtons.forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
    });
  });

  // Image preview functionality
  document.getElementById("image").addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      previewImage.src = reader.result;
      previewImage.style.display = "block";
    };
    reader.readAsDataURL(file);
  });

  // Form submission
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    errorMsg.style.display = "none";
    outputSection.style.display = "none";

    const fileInput = document.getElementById("image");
    if (!fileInput.files[0]) {
      errorMsg.textContent = "Sube una imagen primero.";
      errorMsg.style.display = "block";
      return;
    }

    const formData = new FormData();
    formData.append("image", fileInput.files[0]);
    formData.append("desc", document.getElementById("desc").value);
    formData.append("tone", document.getElementById("tone").value);
    formData.append("platform", document.getElementById("platform").value);

    submitBtn.disabled = true;
    submitBtn.textContent = "Generando...";

    try {
      const res = await fetch("/generate_post", {
        method: "POST",
        body: formData
      });

      if (!res.ok) {
        throw new Error("Error en la API: " + res.status);
      }

      const data = await res.json();

      platformBadge.textContent = data.platform || "";
      contentText.textContent = data.content || "";

      if (Array.isArray(data.hashtags) && data.hashtags.length > 0) {
        hashtagsText.textContent = "Hashtags: " + data.hashtags.join(" ");
      } else {
        hashtagsText.textContent = "";
      }

      rawJson.textContent = JSON.stringify(data.raw_structure || {}, null, 2);

      outputSection.style.display = "flex";

    } catch (err) {
      errorMsg.textContent = "Ocurrió un error: " + err.message;
      errorMsg.style.display = "block";
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Generar publicación";
      showMessage("Diseño de historia.", 'success');
    }
  });

  // Make necessary elements globally available for supabase-handler.js
  window.rawJson = rawJson;
  window.toneInput = toneInput;
  window.supabaseBtn = document.getElementById("supabaseBtn");
});