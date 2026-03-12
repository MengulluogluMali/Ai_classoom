document.getElementById("loginForm").addEventListener("submit", function(event) {

    event.preventDefault();

    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    const correctEmail = "admin@example.com";
    const correctPassword = "123456";

    if(email === correctEmail && password === correctPassword) {
        document.getElementById("message").innerText = "Login successful!";
        window.location.href = "dashboard.html";
    } else {
        document.getElementById("message").innerText = "Wrong email or password.";
    }

});
