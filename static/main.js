 document.addEventListener("DOMContentLoaded", function () {
    console.log("JavaScript Loaded ");
    
   const categoryBtn = document.getElementById("category-btn");
   const categoryMenu = document.getElementById("category-menu");

    if (categoryBtn && categoryMenu) {
         console.log("Elements Found ");
        
         categoryBtn.addEventListener("click", function (event) {
            event.stopPropagation();
            categoryMenu.classList.toggle("hidden");
             console.log("Menu Toggled ");
         });

         document.addEventListener("click", function (event) {
            if (!categoryBtn.contains(event.target) && !categoryMenu.contains(event.target)) {
                 categoryMenu.classList.add("hidden");
                 console.log("Menu Closed ");
             }
         });
     } else {
         console.error(" خطأ: لم يتم العثور على عناصر القائمة.");
     }
//صندوق الاشتراكات البريديه
     document.getElementById("subscription-form").addEventListener("submit", function(event) {
         event.preventDefault();
         
         let email = document.getElementById("email").value;
         let message = document.getElementById("message");
 
         if (validateEmail(email)) {
             message.style.color = "green";
             message.textContent = "تم الاشتراك بنجاح!";
             document.getElementById("email").value = "";
         } else {
             message.style.color = "red";
             message.textContent = "الرجاء إدخال بريد إلكتروني صحيح.";
         }
     });
 
     function validateEmail(email) {
         let regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
         return regex.test(email);
     }

 });
 
