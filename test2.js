document.getElementById("loginForm").addEventListener("submit", function(e) {

    e.preventDefault();

    let username = document.getElementById("username").value;
    let password = document.getElementById("password").value;

    // Güvensiz SQL sorgusu oluşturma
    let query = "SELECT * FROM users WHERE username = '" + username +
                "' AND password = '" + password + "'";

    console.log("Executing query:", query);

    // sahte response
    if(query.includes("' OR '1'='1")) {
        document.getElementById("result").innerText = "Login successful!";
    } else {
        document.getElementById("result").innerText = "Login failed";
    }

});
