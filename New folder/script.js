document.addEventListener('DOMContentLoaded', () => {
    const bookingForm = document.getElementById('booking-form');

    if (bookingForm) {
        bookingForm.addEventListener('submit', (event) => {
            event.preventDefault();

            const trek = document.getElementById('trek').value;
            const name = document.getElementById('name').value;
            const email = document.getElementById('email').value;

            console.log('Booking Details:');
            console.log(`Trek: ${trek}`);
            console.log(`Name: ${name}`);
            console.log(`Email: ${email}`);

            alert('Your booking has been received! We will contact you shortly.');
            bookingForm.reset();
        });
    }

    const bookingOptions = document.querySelectorAll('.option');
    bookingOptions.forEach(option => {
        option.addEventListener('click', () => {
            const section = option.querySelector('span').textContent.toLowerCase().replace(' ', '-');
            if (section === 'book-a-trek') {
                document.getElementById('trek-booking').scrollIntoView({ behavior: 'smooth' });
            } else if (section === 'rent-gear') {
                document.getElementById('gear-rentals').scrollIntoView({ behavior: 'smooth' });
            } else if (section === 'upcoming-treks') {
                document.getElementById('upcoming-treks').scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
});