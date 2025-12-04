// Supabase functionality
async function SaveSupabase() {
  const parsedJson = JSON.parse(rawJson.innerHTML.replace(/\n/g, ''));
  const bodycontent = {
    "body": parsedJson.body,
    "hook": parsedJson.hook,
    "full_text": parsedJson,
    "call_to_action": parsedJson.call_to_action
  };

  const metadata = {
    "benefits": parsedJson.benefits,
    "hashtags": parsedJson.hashtags,
    "platform": document.getElementById("platform").value,
  }

  console.log("linea 355 - bodycontent = ", bodycontent);
  console.log("linea 363 - metadata = ", metadata);

  const filepath = document.getElementById("image").files[0];
  console.log("linea 363 - filepath = ", filepath.name);

  supabaseBtn.disabled = true;
  showMessage("Guardando imagen...", "loading");

  try {
    const imagedata = await fileToBase64(filepath);
    console.log("image data done");

    const options = {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', },
      body: JSON.stringify({
        user_id: 'demo_user',
        title: parsedJson.headline,
        tone: toneInput.value,
        content: bodycontent,
        images: filepath.name,
        imagedata: imagedata,
        status: 'published',
        version: '1',
        metadata: metadata,
      })
    };

    console.log("options: ", options)
    const response = await fetch("http://localhost:5000/upload", options);
    const result = await response.json();
    console.log("linea 380 - result = ", result);

    console.log("response.ok: ", response.ok)

    if (response.ok) {
      showMessage("Historia guardada", 'success');
    } else {
      showMessage(`Error: ${result.error}`, 'error');
    }
  } catch (error) {
    showMessage(`${error.message}`, 'error');
    console.error("Upload error:", error);
  } finally {
    supabaseBtn.disabled = false;
  }
}

function fileToBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result.split(',')[1]);
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
}

// Initialize Supabase button event listener
document.addEventListener('DOMContentLoaded', function () {
  const supabaseBtn = document.getElementById("supabaseBtn");
  if (supabaseBtn) {
    supabaseBtn.addEventListener("click", SaveSupabase);
  }
});