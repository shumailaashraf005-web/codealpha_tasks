/* =========================================
   SOCIALHUB - JAVASCRIPT
========================================= */

document.addEventListener("DOMContentLoaded", function () {

    /* =====================================
       DELETE CONFIRMATION
    ===================================== */

    const deleteButtons = document.querySelectorAll(
        ".delete-btn, .delete-comment"
    );

    deleteButtons.forEach(function (button) {

        button.addEventListener("click", function (event) {

            const message = button.classList.contains("delete-comment")
                ? "Are you sure you want to delete this comment?"
                : "Are you sure you want to delete this post?";

            if (!confirm(message)) {
                event.preventDefault();
            }

        });

    });


    /* =====================================
       AUTO HIDE DJANGO MESSAGES
    ===================================== */

    const messages = document.querySelectorAll(
        ".message, .messages li"
    );

    messages.forEach(function (message) {

        setTimeout(function () {

            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 400);

        }, 4000);

    });


    /* =====================================
       COMMENT INPUT
    ===================================== */

    const commentInputs = document.querySelectorAll(
        ".comment-form input"
    );

    commentInputs.forEach(function (input) {

        input.addEventListener("focus", function () {

            input.parentElement.classList.add(
                "comment-form-active"
            );

        });

        input.addEventListener("blur", function () {

            input.parentElement.classList.remove(
                "comment-form-active"
            );

        });

    });


    /* =====================================
       FOLLOW BUTTON FEEDBACK
    ===================================== */

    const followButtons = document.querySelectorAll(
        ".follow-btn"
    );

    followButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            button.style.opacity = "0.7";
            button.style.pointerEvents = "none";

        });

    });


    /* =====================================
       LIKE BUTTON FEEDBACK
    ===================================== */

    const likeButtons = document.querySelectorAll(
        ".like-btn"
    );

    likeButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            button.style.transform = "scale(0.95)";

            setTimeout(function () {

                button.style.transform = "scale(1)";

            }, 150);

        });

    });


    /* =====================================
       BUTTON HOVER ACCESSIBILITY
    ===================================== */

    const buttons = document.querySelectorAll(
        "button, .primary-btn, .create-action"
    );

    buttons.forEach(function (button) {

        button.addEventListener("mouseenter", function () {
            button.style.cursor = "pointer";
        });

    });

});
function toggleComments(postId) {

    const comments = document.getElementById(
        "comments-" + postId
    );

    const likes = document.getElementById(
        "likes-" + postId
    );


    if (comments.style.display === "none") {

        comments.style.display = "block";

        if (likes) {
            likes.style.display = "none";
        }

    } else {

        comments.style.display = "none";

    }
}


function toggleLikes(postId) {

    const likes = document.getElementById(
        "likes-" + postId
    );

    const comments = document.getElementById(
        "comments-" + postId
    );


    if (likes.style.display === "none") {

        likes.style.display = "block";

        if (comments) {
            comments.style.display = "none";
        }

    } else {

        likes.style.display = "none";

    }
}