const openBtn = document.getElementById("openForm");

const closeBtn = document.querySelector(".close");
const sendBtn = document.querySelector(".send");


openBtn.onclick = () => overlay.classList.add("active");
closeBtn.onclick = () => overlay.classList.remove("active");

sendBtn.onclick = async () => {
  const inputs = document.querySelectorAll(".form-box input, .form-box textarea");



  try {
    const response = await fetch("/send", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(data)
    });

    if (!response.ok) {
      throw new Error("Server error");
    }

    alert("Request sent successfully");
    overlay.classList.remove("active");

  } catch (err) {
    alert("Cannot send request. Check your server.");
    console.error(err);
  }
};

const data = {
  first_name: document.getElementById("first_name").value,
  last_name: document.getElementById("last_name").value,
  email: document.getElementById("email_use").value,  // بدل phone
  country: document.getElementById("country").value,
  
};

function showEmailCard() {
  const emailCard = document.querySelector('.email-card');
  emailCard.classList.add('active'); // يضيف الكلاس لتفعيل الحركة
}

function showPhone() {
  document.getElementById("phoneCard").classList.add("active");
}
