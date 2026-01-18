function registerUser() {
  console.log("Register button clicked");

  const data = {
    name: document.getElementById("name").value,
    email: document.getElementById("email").value,
    password: document.getElementById("password").value,
    genre: document.getElementById("genre").value,
    language: document.getElementById("language").value
  };

  console.log("Sending data:", data);

  fetch("http://127.0.0.1:5000/register", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(data)
  })
  .then(response => {
    console.log("Response status:", response.status);
    return response.json();
  })
  .then(result => {
    console.log("Server response:", result);
    document.getElementById("result").innerText = result.message;
  })
  .catch(error => {
    console.error("Fetch error:", error);
    document.getElementById("result").innerText = "Error connecting to server";
  });
}
