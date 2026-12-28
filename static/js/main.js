document.addEventListener('DOMContentLoaded', function () {

    const searchToggle = document.getElementById('searchToggle');
    const searchBar = document.getElementById('searchBar');

    if (searchToggle && searchBar) {

        searchToggle.addEventListener('click', function () {

            searchBar.hidden = !searchBar.hidden;

            searchToggle.setAttribute(
                'aria-expanded',
                String(!searchBar.hidden)
            );

            if (!searchBar.hidden) {
                searchBar.querySelector('input').focus();
            }

        });

    }

});


function previewRegistration(form) {

    const password = form.querySelector('#password');
    const confirmPassword = form.querySelector('#confirmPassword');
    const message = form.querySelector('.form-message');

    confirmPassword.setCustomValidity('');

    if (!form.reportValidity()) {
        return;
    }

    if (password.value !== confirmPassword.value) {

        confirmPassword.setCustomValidity(
            'Passwords do not match.'
        );

        confirmPassword.reportValidity();
        return;
    }

    message.textContent =
        'Form validation successful. Account creation is not enabled yet.';

    message.hidden = false;
}



function previewEnquiry(form) {

    if (!form.reportValidity()) {
        return;
    }

    const message = form.querySelector('.form-message');

    message.textContent =
        'Form validation successful. Enquiry submission is not enabled yet.';

    message.hidden = false;
}


// Photograph preview

document.addEventListener('DOMContentLoaded', function () {

    const photoInput = document.getElementById('itemPhoto');
    const photoPreview = document.getElementById('photoPreview');

    let previewUrl = null;

    if (photoInput && photoPreview) {

        photoInput.addEventListener('change', function () {

            photoInput.setCustomValidity('');

            if (previewUrl) {
                URL.revokeObjectURL(previewUrl);
                previewUrl = null;
            }

            photoPreview.hidden = true;
            photoPreview.removeAttribute('src');

            const file = this.files[0];

            if (!file) {
                return;
            }

            const allowedTypes = [
                'image/jpeg',
                'image/png',
                'image/webp'
            ];

            if (!allowedTypes.includes(file.type)) {

                photoInput.setCustomValidity(
                    'Please select a JPG, PNG or WebP image.'
                );

                photoInput.reportValidity();
                return;
            }

            previewUrl = URL.createObjectURL(file);

            photoPreview.src = previewUrl;
            photoPreview.hidden = false;

        });

    }

    // Prevent preview forms from submitting any data.

    document.querySelectorAll('.preview-form').forEach(function (form) {

        form.addEventListener('submit', function (event) {
            event.preventDefault();
        });

    });

});
