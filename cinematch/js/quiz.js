function check(answer) {
  if (answer === "Parasite") {
    document.getElementById("result").innerText = "✅ Correct!";
  } else {
    document.getElementById("result").innerText = "❌ Wrong Answer";
  }
}
