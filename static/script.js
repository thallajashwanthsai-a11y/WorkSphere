
document.addEventListener("DOMContentLoaded", function () {

    // Set minimum due date to today.
    const dueDateInputs = document.querySelectorAll('input[name="due_date"]');

    const today = new Date();
    const localToday = new Date(
        today.getTime() - today.getTimezoneOffset() * 60000
    ).toISOString().split("T")[0];

    dueDateInputs.forEach(function (input) {
        input.min = localToday;
    });

    // Prevent empty or whitespace-only task titles.
    const taskForm = document.getElementById("taskForm");

    if (taskForm) {
        taskForm.addEventListener("submit", function (event) {
            const title = document.getElementById("title");

            if (!title.value.trim()) {
                event.preventDefault();
                alert("Please enter a task title.");
                title.focus();
            }
        });
    }

    // Automatically hide flash messages.
    const flashMessages = document.querySelectorAll(".flash");

    flashMessages.forEach(function (message) {
        setTimeout(function () {
            message.style.transition = "opacity 0.4s ease";
            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 400);
        }, 3500);
    });

});
