const user = localStorage.getItem("user");
document.getElementById("welcome").innerText =
  "Welcome back, " + user + "!";

function logout() {
  localStorage.clear();
}
