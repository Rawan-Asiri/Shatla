document.getElementById("togglePassword").addEventListener("click", function() {
    let passwordField = document.getElementById("password");
    let toggleIcon = document.getElementById("togglePassword");

    if (passwordField.type === "password") {
        passwordField.type = "text";
        toggleIcon.src = "/static/images/visible.png"; 
    } else {
        passwordField.type = "password";
        toggleIcon.src = "/static/images/eyebrow.png"; 
    }
});

document.getElementById('form').addEventListener('submit', function(event) {
    event.preventDefault();
    
    const maill = document.getElementById('maill').value;
    const password = document.getElementById('password').value;

    fetch('/login', {  
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ maill, password })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            document.getElementById('loginSection').style.display = 'none';
            document.getElementById('reportForm').style.display = 'block';
        } else {
            alert('اسم المستخدم أو كلمة المرور غير صحيحة');
        }
    });

    document.getElementById("signup-form").addEventListener("submit", function(event) {
        event.preventDefault(); // منع الإرسال الافتراضي
        let username = document.getElementById("username").value;
        let email = document.getElementById("email").value;
        let password = document.getElementById("password").value;
        
        if (username && email && password) {
            document.getElementById("message").style.color = "green";
            document.getElementById("message").textContent = "تم إنشاء الحساب بنجاح!";
        } else {
            document.getElementById("message").style.color = "red";
            document.getElementById("message").textContent = "يرجى ملء جميع الحقول.";
        }
    });
    
  
    //  انشاء حساب

    document.getElementById("register-form").addEventListener("submit", function(event) {
        event.preventDefault(); // منع الإرسال الافتراضي
    
        const accountType = document.querySelector('input[name="account-type"]:checked').value;
    
        if (accountType === "expert") {
            window.location.href = "/expert"; // ربط مع expert.html
        } else {
            window.location.href = "/dashboard"; // ربط مع صفحة المستخدم
        }
    });
});


