document.addEventListener("DOMContentLoaded", function() {
  const form = document.querySelector("form");

  form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const uri = form.querySelector("[name='uri']").value;
    const database = form.querySelector("[name='database']").value;
    const username = form.querySelector("[name='username']").value;
    const password = form.querySelector("[name='password']").value;

    try {
      const response = await fetch("/auth", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ uri, database, username, password })
      });

      if (response.ok) {
        window.location.href = "/customers/page";
      } else {
        alert("Login failed!");
      }
    } catch (error) {
      alert("Error: " + error);
    }
  });
});
