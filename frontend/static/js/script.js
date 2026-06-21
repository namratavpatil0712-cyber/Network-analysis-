<script>
    // १. विभाग बदलण्याचे (Tabs) लॉजिक
    function toggleMode(mode) {
        const loginSec = document.getElementById('login-section');
        const regSec = document.getElementById('register-section');
        const tabLog = document.getElementById('tab-log');
        const tabReg = document.getElementById('tab-reg');

        if (mode === 'login') {
            if(loginSec) loginSec.style.display = 'block';
            if(regSec) regSec.style.display = 'none';
            tabLog.classList.add('active');
            tabReg.classList.remove('active');
        } else {
            if(loginSec) loginSec.style.display = 'none';
            if(regSec) regSec.style.display = 'block';
            tabLog.classList.remove('active');
            tabReg.classList.add('active');
        }
    }

    // २. रजिस्ट्रेशन आणि डेटा सबमिशन (Method Not Allowed Fix)
    const registrationForm = document.getElementById('register-section'); // खात्री करा की Form चा ID हाच आहे
    if (registrationForm) {
        registrationForm.addEventListener('submit', function (e) {
            e.preventDefault(); // ✅ फॉर्म सबमिट होऊन पेज रिफ्रेश होण्यापासून थांबवते

            // HTML मधून व्हॅल्यूज गोळा करणे (IDs बरोबर मॅच केले आहेत)
            const formData = {
                name: document.getElementById('regName').value,
                email: document.getElementById('regId').value + "@portal.com", // युजर आयडीचा ईमेल म्हणून वापर
                state: document.getElementById('regState').value,
                city: document.getElementById('regCity').value,
                sector: "Portal Registration",
                description: "New Account Creation"
            };

            console.log("Sending Data to Backend:", formData);

            // Fetch API कॉल
            fetch('/register_complaint', {
                method: 'POST',
                headers: { 
                    'Content-Type': 'application/json',
                    'Accept': 'application/json'
                },
                body: JSON.stringify(formData)
            })
            .then(res => {
                if (res.status === 405) {
                    throw new Error("405 Error: बॅकएंडमध्ये POST मेथड अलाउड नाही. app.py तपासा.");
                }
                return res.json();
            })
            .then(data => {
                if (data.success) {
                    // लोकल स्टोअरेजमध्ये डेटा सेव्ह करा (लॉगिनसाठी)
                    const userData = {
                        name: document.getElementById('regName').value,
                        id: document.getElementById('regId').value,
                        pass: document.getElementById('regPass').value
                    };
                    localStorage.setItem(userData.id, JSON.stringify(userData));

                    alert("✅ यशस्वी नोंदणी!\nतुमचा तिकीट आयडी: " + data.enroll_key);
                    toggleMode('login'); // लॉगिन कडे वळवा
                } else {
                    alert("❌ डेटाबेस एरर: " + data.error);
                }
            })
            .catch(err => {
                console.error("Critical Error:", err);
                alert("बॅकएंड सर्व्हरशी संपर्क तुटला: " + err.message);
            });
        });
    }

    // ३. लॉगिन लॉजिक
    const loginForm = document.getElementById('login-section');
    if (loginForm) {
        loginForm.addEventListener('submit', function (e) {
            e.preventDefault();
            const id = document.getElementById('loginId').value;
            const pass = document.getElementById('loginPass').value;
            const storedUser = localStorage.getItem(id);

            if (storedUser) {
                const user = JSON.parse(storedUser);
                if (user.pass === pass) {
                    alert("स्वागत आहे, " + user.name + "!");
                    // Store user info but stay on current page (home)
                    localStorage.setItem('loggedInUser', JSON.stringify(user));
                    // Reload current page to show logged in state
                    location.reload();
                } else {
                    alert("❌ पासवर्ड चुकीचा आहे!");
                }
            } else {
                alert("❌ युजर सापडला नाही!");
            }
        });
    }

    // ४. विसरलेला पासवर्ड
    function handleForgotPass() {
        const id = prompt("तुमचा युजर आयडी टाका:");
        if (id) {
            const user = localStorage.getItem(id);
            if (user) {
                alert("तुमचा पासवर्ड आहे: " + JSON.parse(user).pass);
            } else {
                alert("आयडी सापडला नाही.");
            }
        }
    }
</script>